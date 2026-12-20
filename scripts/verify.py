#!/usr/bin/env python3
"""Run every Python block in the study material and compare it with the documented output.

Usage:
    uv run --python 3.13 --no-project scripts/verify.py                 # check everything
    uv run --python 3.13 --no-project scripts/verify.py --update        # rewrite outputs from real runs
    uv run --python 3.13 --no-project scripts/verify.py 02-list.md      # only these files
    uv run --python 3.13 --no-project --with pydantic scripts/verify.py --third-party
                                                                        # also run third-party blocks

How blocks are handled:
    ```python   runs in a fresh process, saved as main.py in an empty temporary folder.
                Whatever it prints (stdout and stderr, in order) is its output.
    other fences (```text, ```bash ...) are never run.

Markers go on the line right before the opening fence (blank lines in between are fine):
    <!-- verify: error TypeError -->   the block must stop with this uncaught exception
    <!-- verify: skip third-party -->  needs a package outside the standard library; runs only
                                       with --third-party
    <!-- verify: skip <reason> -->     never run (for example an infinite loop)

Output sections look like this and hold the exact output:
    <!-- output -->
    ```text
    ...
    ```
    <!-- /output -->

A section right after a block (only blank lines in between) is that block's output.
A section inside a <details> answer belongs to the blocks above the <details> that print
something, in order: for "which one fails" questions the first section is A's, the second B's.
The number of sections in the <details> must equal the number of those blocks. A block that
prints something must have its section before the next heading, `---` or <details>.
A skipped block keeps the section right after it, unchecked.

Each block runs twice, with PYTHONHASHSEED 0 and 1, so output that depends on set or dict order
of strings is reported. Memory addresses (0x...) are ignored when comparing. In tracebacks the
temporary folder is removed (frames show "main.py") and library frames show <stdlib>/... or
<site-packages>/... instead of this machine's install paths.

Chapter layout (files named NN-*.md):
    # 第 N 章 標題【必考】
    > **一句話重點**：...                     the only thing before the first concept
    ## N.M 考點【必考|常考|加分】              M counts from 1; no other headings
        <details><summary>觀念說明</summary>    first, exactly once
        **題 k**（猜輸出|A 和 B 哪個會報錯|Debug）...   code, then <details><summary>答案</summary>;
                                               k counts from 1 through the whole chapter
        **口答**：...？                        optional, last, then
        <details><summary>20 秒口答與追問</summary>

Links in every file: a link to another file must point to a file that exists, and a #anchor
must match a heading there (GitHub's anchor rules).
"""

from __future__ import annotations

import argparse
import difflib
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = (3, 13)
THIRD_PARTY = {"pydantic", "httpx", "requests", "openai", "anthropic", "tenacity"}

# Library frames in tracebacks would show this machine's install paths: (path, placeholder).
PATH_ALIASES: list[tuple[str, str]] = []
# Headings of every file a link points into: path -> GitHub anchors.
ANCHORS: dict[Path, set[str]] = {}

FENCE_OPEN = re.compile(r"^(`{3,})([\w+-]*)\s*$")
MARKER = re.compile(r"^<!--\s*verify:\s*([\w-]+)\s*(.*?)\s*-->\s*$")
HEADING = re.compile(r"^#{1,6}\s")
IMPORT = re.compile(r"^\s*(?:from|import)\s+(\w+)", re.MULTILINE)
ADDRESS = re.compile(r"0x[0-9a-fA-F]+")
EXC_LINE = re.compile(r"^([\w.]+)(?::|$)")
OUTPUT_BEGIN = "<!-- output -->"
OUTPUT_END = "<!-- /output -->"

CHAPTER_FILE = re.compile(r"^(\d{2})-[\w-]+\.md$")
TITLE = re.compile(r"^# 第 (\d+) 章 .+【(必考|常考|加分)】$")
ONE_LINER = "> **一句話重點**："
CONCEPT = re.compile(r"^## (\d+)\.(\d+) .+【(必考|常考|加分)】$")
QUESTION = re.compile(r"^\*\*題 (\d+)\*\*（(猜輸出|A 和 B 哪個會報錯|Debug)）\S")
SPOKEN = re.compile(r"^\*\*口答\*\*：\S")
SUMMARY = re.compile(r"^<summary>(.+)</summary>$")
FOLD_CONCEPT, FOLD_ANSWER, FOLD_SPOKEN = "觀念說明", "答案", "20 秒口答與追問"
LINK = re.compile(r"\]\(([^)\s]+)\)")


@dataclass
class Result:
    returncode: int
    output: str  # normalized text, no trailing newline


@dataclass
class Block:
    start: int  # line index of the opening fence
    end: int  # line index of the closing fence
    code: str
    marker: str | None = None  # "error" | "skip" | None
    arg: str = ""  # exception name or skip reason
    result: Result | None = None

    @property
    def runs(self) -> bool:
        return self.marker != "skip"


@dataclass
class Section:
    start: int  # line index of <!-- output -->
    end: int  # line index of <!-- /output -->
    body: list[str]


@dataclass
class Flush:
    line: int


@dataclass
class DetailsOpen:
    line: int


@dataclass
class DetailsClose:
    line: int


@dataclass
class Stats:
    ran: int = 0
    errors: int = 0
    skipped: list[str] = field(default_factory=list)


# --------------------------------------------------------------------------- running


def run_once(python: str, code: str, seed: str) -> Result:
    with tempfile.TemporaryDirectory() as tmp:
        real = os.path.realpath(tmp)
        (Path(real) / "main.py").write_text(code, encoding="utf-8")
        env = {
            "PATH": os.environ.get("PATH", ""),
            "HOME": os.environ.get("HOME", ""),
            "PYTHONHASHSEED": seed,
            "PYTHONIOENCODING": "utf-8",
            "PYTHONUTF8": "1",
            "PYTHON_COLORS": "0",
            "NO_COLOR": "1",
        }
        proc = subprocess.run(
            [python, "-u", "main.py"],
            cwd=real,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
    out = proc.stdout.replace(real + os.sep, "").replace(tmp + os.sep, "")
    for path, alias in PATH_ALIASES:
        out = out.replace(path, alias)
    lines = [ln.rstrip() for ln in out.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return Result(proc.returncode, "\n".join(lines))


def run_block(python: str, block: Block) -> Result:
    first = run_once(python, block.code, "0")
    second = run_once(python, block.code, "1")
    if same(first.output, second.output) and first.returncode == second.returncode:
        return first
    return Result(-1, "OUTPUT DEPENDS ON PYTHONHASHSEED (set/dict order of str?)\n" + first.output)


def same(a: str, b: str) -> bool:
    return ADDRESS.sub("0x…", a) == ADDRESS.sub("0x…", b)


def exception_name(output: str) -> str | None:
    for line in reversed(output.splitlines()):
        if line.strip():
            m = EXC_LINE.match(line)
            return m.group(1).rsplit(".", 1)[-1] if m else None
    return None


def render(output: str) -> list[str]:
    return [OUTPUT_BEGIN, "```text", *output.splitlines(), "```", OUTPUT_END]


# --------------------------------------------------------------------------- parsing


def find_marker(lines: list[str], fence: int) -> tuple[str | None, str]:
    k = fence - 1
    while k >= 0 and not lines[k].strip():
        k -= 1
    if k >= 0:
        m = MARKER.match(lines[k].strip())
        if m:
            return m.group(1), m.group(2)
    return None, ""


Event = Block | Section | Flush | DetailsOpen | DetailsClose


def parse(lines: list[str], rel: str, failures: list[str]) -> list[Event]:
    events: list[Event] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = FENCE_OPEN.match(line)
        if m:
            ticks, lang = m.group(1), m.group(2).lower()
            j = i + 1
            while j < len(lines) and lines[j].rstrip() != ticks:
                j += 1
            if j >= len(lines):
                failures.append(f"{rel}:{i + 1}: unclosed code fence")
                break
            if lang == "python":
                marker, arg = find_marker(lines, i)
                if marker not in (None, "error", "skip"):
                    failures.append(f"{rel}:{i + 1}: unknown marker 'verify: {marker}'")
                if marker == "error" and not arg:
                    failures.append(f"{rel}:{i + 1}: 'verify: error' needs an exception name")
                code = "\n".join(lines[i + 1 : j]) + "\n"
                events.append(Block(i, j, code, marker, arg))
            i = j + 1
            continue
        stripped = line.strip()
        if MARKER.match(stripped):
            k = i + 1
            while k < len(lines) and not lines[k].strip():
                k += 1
            nxt = FENCE_OPEN.match(lines[k]) if k < len(lines) else None
            if not nxt or nxt.group(2).lower() != "python":
                failures.append(f"{rel}:{i + 1}: marker is not followed by a python block")
        if stripped == OUTPUT_BEGIN:
            e = i + 1
            while e < len(lines) and lines[e].strip() != OUTPUT_END:
                e += 1
            if e >= len(lines):
                failures.append(f"{rel}:{i + 1}: output section is not closed")
                break
            events.append(Section(i, e, lines[i + 1 : e]))
            i = e + 1
            continue
        if stripped.startswith("<details"):
            events.append(DetailsOpen(i))
        elif stripped == "</details>":
            events.append(DetailsClose(i))
        elif HEADING.match(line) or stripped == "---":
            events.append(Flush(i))
        i += 1
    events.append(Flush(len(lines)))
    return events


# --------------------------------------------------------------------------- layout


def fence_mask(lines: list[str]) -> list[bool]:
    """True for every line of a code fence, the fence lines included."""
    mask, ticks = [False] * len(lines), ""
    for i, line in enumerate(lines):
        m = FENCE_OPEN.match(line)
        if ticks:
            mask[i] = True
            if line.rstrip() == ticks:
                ticks = ""
        elif m:
            mask[i] = True
            ticks = m.group(1)
    return mask


def check_layout(lines: list[str], rel: str, chapter: int, failures: list[str]) -> None:
    """Chapter files: title, one-liner, then concepts that each hold folds and questions in order."""
    fence = fence_mask(lines)
    if not lines or not (m := TITLE.match(lines[0])) or int(m.group(1)) != chapter:
        failures.append(f"{rel}:1: first line should be '# 第 {chapter} 章 標題【必考|常考|加分】'")

    starts = [i for i, line in enumerate(lines) if not fence[i] and line.startswith("#") and i > 0]
    first = starts[0] if starts else len(lines)
    top = [(i, lines[i].strip()) for i in range(1, first) if lines[i].strip() not in ("", "---")]
    if not top or not top[0][1].startswith(ONE_LINER) or any(not t.startswith(">") for _, t in top):
        line = top[0][0] + 1 if top else 2
        failures.append(f"{rel}:{line}: before the first concept there should only be one '{ONE_LINER}' paragraph")

    question = 0
    for n, s in enumerate(starts, 1):
        e = starts[n] if n < len(starts) else len(lines)
        m = CONCEPT.match(lines[s])
        if not m:
            failures.append(f"{rel}:{s + 1}: only '## {chapter}.M 考點【必考|常考|加分】' headings are allowed")
            continue
        if (int(m.group(1)), int(m.group(2))) != (chapter, n):
            failures.append(f"{rel}:{s + 1}: concept should be numbered {chapter}.{n}")

        # Walk the concept: folds, question lines, spoken-answer line, python blocks.
        tokens: list[tuple[str, int, str]] = []
        for i in range(s + 1, e):
            text = lines[i].strip()
            if fence[i]:
                if FENCE_OPEN.match(lines[i]) and FENCE_OPEN.match(lines[i]).group(2).lower() == "python":
                    tokens.append(("code", i, ""))
            elif sm := SUMMARY.match(text):
                prev = next((lines[k].strip() for k in range(i - 1, s, -1) if lines[k].strip()), "")
                if prev != "<details>":
                    failures.append(f"{rel}:{i + 1}: <summary> should come right after <details>")
                tokens.append(("fold", i, sm.group(1)))
            elif qm := QUESTION.match(text):
                tokens.append(("question", i, qm.group(1)))
            elif text.startswith("**題"):
                failures.append(f"{rel}:{i + 1}: question line should be '**題 k**（猜輸出|A 和 B 哪個會報錯|Debug）標題'")
            elif SPOKEN.match(text):
                tokens.append(("spoken", i, ""))

        where = f"{rel}:{s + 1}"
        folds = [t for t in tokens if t[0] == "fold"]
        if not folds or folds[0][2] != FOLD_CONCEPT or next(t for t in tokens if t[0] != "code") != folds[0]:
            failures.append(f"{where}: a concept should open with a '{FOLD_CONCEPT}' fold")
        if [t[2] for t in folds].count(FOLD_CONCEPT) > 1:
            failures.append(f"{where}: only one '{FOLD_CONCEPT}' fold per concept")
        rest = [t for t in tokens if t[0] != "fold" or t[2] != FOLD_CONCEPT]
        k = 0
        while k < len(rest):
            kind, i, arg = rest[k]
            if kind == "question":
                question += 1
                if int(arg) != question:
                    failures.append(f"{rel}:{i + 1}: question should be numbered 題 {question}")
                k += 1
                codes = 0
                while k < len(rest) and rest[k][0] == "code":
                    codes, k = codes + 1, k + 1
                if not codes:
                    failures.append(f"{rel}:{i + 1}: question has no python block")
                if k >= len(rest) or rest[k][:1] != ("fold",) or rest[k][2] != FOLD_ANSWER:
                    failures.append(f"{rel}:{i + 1}: question should be followed by an '{FOLD_ANSWER}' fold")
                    continue
                k += 1
                while k < len(rest) and rest[k][0] == "code":  # code inside the answer
                    k += 1
            elif kind == "spoken":
                k += 1
                if k >= len(rest) or rest[k][:1] != ("fold",) or rest[k][2] != FOLD_SPOKEN:
                    failures.append(f"{rel}:{i + 1}: 口答 should be followed by a '{FOLD_SPOKEN}' fold")
                    continue
                if k != len(rest) - 1:
                    failures.append(f"{rel}:{i + 1}: 口答 should be the last item of the concept")
                k += 1
            elif kind == "fold":
                failures.append(f"{rel}:{i + 1}: unexpected fold '{arg}' (allowed: {FOLD_CONCEPT}, "
                                f"{FOLD_ANSWER} after a question, {FOLD_SPOKEN} after 口答)")
                k += 1
            else:
                k += 1  # code in the concept fold or outside questions


# --------------------------------------------------------------------------- links


def slugify(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop punctuation, spaces become hyphens."""
    text = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return text.replace(" ", "-")


def anchors_of(path: Path) -> set[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    fence, found, counts = fence_mask(lines), set(), {}
    for i, line in enumerate(lines):
        h = HEADING.match(line)
        if h and not fence[i]:
            slug = slugify(line[len(h.group(0)):])
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            found.add(slug if n == 0 else f"{slug}-{n}")
    return found


def check_links(path: Path, lines: list[str], rel: str, failures: list[str], cache: dict) -> None:
    fence = fence_mask(lines)
    for i, line in enumerate(lines):
        if fence[i]:
            continue
        for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / file_part).resolve() if file_part else path
            if not dest.exists():
                failures.append(f"{rel}:{i + 1}: link to missing file {file_part}")
                continue
            if anchor and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors_of(dest)
                if anchor not in cache[dest]:
                    failures.append(f"{rel}:{i + 1}: link to missing heading #{anchor} in {dest.name}")


# --------------------------------------------------------------------------- checking


def check_result(block: Block, rel: str, failures: list[str]) -> None:
    res = block.result
    assert res is not None
    where = f"{rel}:{block.start + 1}"
    home = os.path.expanduser("~")
    if home != "~" and home in res.output:
        failures.append(f"{where}: output contains a local path under {home}")
    if res.returncode == -1:
        failures.append(f"{where}: {res.output.splitlines()[0]}")
    elif block.marker == "error":
        got = exception_name(res.output) if res.returncode != 0 else None
        if res.returncode == 0:
            failures.append(f"{where}: marked 'verify: error {block.arg}' but ran without error")
        elif got != block.arg:
            failures.append(f"{where}: expected {block.arg}, got {got}:\n    {res.output.splitlines()[-1]}")
    elif res.returncode != 0:
        last = res.output.splitlines()[-1] if res.output else f"exit code {res.returncode}"
        failures.append(f"{where}: unexpected error (mark it 'verify: error ...' if intended):\n    {last}")


def process_file(path: Path, python: str, update: bool, third_party: bool, pool, stats: Stats) -> list[str]:
    rel = os.path.relpath(path, ROOT)
    lines = path.read_text(encoding="utf-8").splitlines()
    failures: list[str] = []
    if m := CHAPTER_FILE.match(path.name):
        check_layout(lines, rel, int(m.group(1)), failures)
    check_links(path, lines, rel, failures, ANCHORS)
    events = parse(lines, rel, failures)

    blocks = [ev for ev in events if isinstance(ev, Block)]
    for b in blocks:
        if b.marker == "skip" and b.arg == "third-party":
            if third_party:
                b.marker = None
            continue
        if b.runs:
            imported = set(IMPORT.findall(b.code)) & THIRD_PARTY
            if imported:
                failures.append(
                    f"{rel}:{b.start + 1}: imports {', '.join(sorted(imported))}; "
                    "mark it '<!-- verify: skip third-party -->'"
                )
                b.marker, b.arg = "skip", "third-party"
    runnable = [b for b in blocks if b.runs]
    for b, res in zip(runnable, pool.map(lambda b: run_block(python, b), runnable), strict=True):
        b.result = res

    replace: dict[int, tuple[int, list[str]]] = {}  # section start -> (section end, new lines)
    insert: dict[int, list[str]] = {}  # after this line -> new lines
    by_end = {b.end: b for b in blocks}
    pending: list[Block] = []  # printed something, no section yet
    waiting: list[Block] | None = None  # blocks whose answers are inside the open <details>
    answers: list[Section] = []

    def compare(b: Block, sec: Section) -> None:
        want = render(b.result.output)
        have = [ln.rstrip() for ln in lines[sec.start : sec.end + 1]]
        if same("\n".join(have), "\n".join(want)):
            return
        if update:
            replace[sec.start] = (sec.end, want)
        else:
            diff = difflib.unified_diff(have, want, "document", "actual", lineterm="", n=1)
            failures.append(
                f"{rel}:{b.start + 1}: output differs from the real result:\n    " + "\n    ".join(list(diff)[:40])
            )

    def missing() -> None:
        for b in pending:
            if update:
                insert[b.end] = ["", *render(b.result.output)]
            else:
                failures.append(f"{rel}:{b.start + 1}: missing output section (run with --update)")
        pending.clear()

    def block_right_before(line: int) -> Block | None:
        k = line - 1
        while k >= 0 and not lines[k].strip():
            k -= 1
        return by_end.get(k)

    for ev in events:
        if isinstance(ev, Block):
            if not ev.runs:
                stats.skipped.append(f"{rel}:{ev.start + 1} ({ev.arg or 'no reason'})")
                continue
            check_result(ev, rel, failures)
            stats.ran += 1
            stats.errors += ev.marker == "error"
            if ev.result.output:
                pending.append(ev)
        elif isinstance(ev, Section):
            b = block_right_before(ev.start)
            if b is not None and not b.runs:
                continue  # output of a skipped block: documented, not checked
            if b is not None:
                if b in pending:
                    pending.remove(b)
                    compare(b, ev)
                else:
                    failures.append(f"{rel}:{ev.start + 1}: output section after a block that prints nothing")
            elif waiting is not None:
                answers.append(ev)
            else:
                failures.append(f"{rel}:{ev.start + 1}: output section is not right after a block or in a <details>")
        elif isinstance(ev, DetailsOpen):
            if waiting is not None:
                failures.append(f"{rel}:{ev.line + 1}: nested <details> is not supported")
            waiting, answers = pending[:], []
            pending.clear()
        elif isinstance(ev, DetailsClose):
            missing()
            if waiting is None:
                failures.append(f"{rel}:{ev.line + 1}: </details> without <details>")
            elif len(answers) != len(waiting):
                failures.append(
                    f"{rel}:{ev.line + 1}: <details> has {len(answers)} output section(s), "
                    f"but {len(waiting)} block(s) above it print something"
                )
            else:
                for b, sec in zip(waiting, answers, strict=True):
                    compare(b, sec)
            waiting = None
        else:
            missing()

    if update and (replace or insert):
        out: list[str] = []
        i = 0
        while i < len(lines):
            if i in replace:
                end, new = replace[i]
                out.extend(new)
                i = end + 1
                continue
            out.append(lines[i])
            if i in insert:
                out.extend(insert[i])
            i += 1
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"  updated {rel}")
    return failures


def default_files() -> list[Path]:
    return sorted(ROOT.glob("*.md"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", type=Path, help="markdown files (default: every .md in the repo root)")
    parser.add_argument("--update", action="store_true", help="rewrite output sections from real results")
    parser.add_argument("--third-party", action="store_true", help="also run blocks marked 'skip third-party'")
    parser.add_argument("--python", default=sys.executable, help="interpreter that runs the blocks")
    args = parser.parse_args()

    version = subprocess.run(
        [args.python, "-c", "import sys; print('%d.%d.%d' % sys.version_info[:3])"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    print(f"Python {version} ({args.python})")
    paths = subprocess.run(
        [args.python, "-c", "import sysconfig as s; print(s.get_path('purelib')); print(s.get_path('stdlib'))"],
        capture_output=True, text=True, check=True,
    ).stdout.split("\n")
    for path, alias in zip(paths[:2], ("<site-packages>", "<stdlib>"), strict=True):
        for variant in {os.path.realpath(path), path}:
            PATH_ALIASES.append((variant + os.sep, alias + "/"))
    if tuple(int(x) for x in version.split(".")[:2]) != EXPECTED_VERSION:
        print(f"  warning: the material was generated with Python {'.'.join(map(str, EXPECTED_VERSION))}; "
              "error messages differ between versions")

    files = [f.resolve() for f in args.files] or default_files()
    total, all_failures = Stats(), []
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as pool:
        for path in files:
            stats = Stats()
            failures = process_file(path, args.python, args.update, args.third_party, pool, stats)
            all_failures += failures
            total.ran += stats.ran
            total.errors += stats.errors
            total.skipped += stats.skipped
            status = "FAIL" if failures else "ok"
            print(f"  {status:4} {os.path.relpath(path, ROOT)}: {stats.ran} ran "
                  f"({stats.errors} expected errors), {len(stats.skipped)} skipped")

    print(f"Total: {total.ran} blocks ran ({total.errors} expected errors), {len(total.skipped)} skipped")
    if total.skipped:
        print("Skipped blocks:")
        for s in total.skipped:
            print(f"  - {s}")
    if all_failures:
        print(f"\n{len(all_failures)} failure(s):")
        for f in all_failures:
            print(f"  - {f}")
        return 1
    print("All blocks verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
