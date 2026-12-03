#!/usr/bin/env python3
"""根据 algo/*.md 里的元信息，重新生成 algo/README.md 的题目索引表。

用法：
    python3 scripts/build_index.py          # 原地更新
    python3 scripts/build_index.py --check  # 只检查，不写文件（CI 用）
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALGO = ROOT / "algo"
README = ALGO / "README.md"
START = "<!-- INDEX:START -->"
END = "<!-- INDEX:END -->"

FIELDS = {
    "题目": "url",
    "难度": "difficulty",
    "主题": "topic",
    "日期": "date",
}
FIELD_RE = {
    key: re.compile(rf"^[-*]\s*{cn}\s*[：:]\s*(.+?)\s*$")
    for cn, key in FIELDS.items()
}
# 文件名不强制：编号可以从文件名（0001-two-sum、1_two_sum）或一级标题（# 0001. 两数之和）里取
NAME_RE = re.compile(r"^(\d{1,4})[-_. ]")
HEADING_RE = re.compile(r"^#\s+(\d{1,4})[.、\s]")


def parse_problem(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    title_match = re.search(r"^#\s+(.+)$", text, re.M)
    title = title_match.group(1).strip() if title_match else path.stem
    title = re.sub(r"^\d{1,4}[.、]\s*", "", title)

    info = {"url": "", "difficulty": "", "topic": "", "date": ""}
    for line in text.splitlines():
        for cn, key in FIELDS.items():
            m = FIELD_RE[key].match(line)
            if m and not info[key]:
                value = m.group(1)
                url = re.search(r"<([^>]+)>", value)
                info[key] = url.group(1) if (key == "url" and url) else value
    return {"file": path.name, "title": title, **info}


def collect() -> list[dict]:
    items = []
    for path in sorted(ALGO.glob("*.md")):
        if path.name == "README.md":
            continue
        item = parse_problem(path)
        # 编号优先级：文件名 > 一级标题 > 留空（按文件名排序）
        m = NAME_RE.match(path.name)
        if not m:
            text = path.read_text(encoding="utf-8")
            h = HEADING_RE.match(text)
            m = h
        item["number"] = m.group(1) if m else ""
        items.append(item)

    def sort_key(item: dict):
        if item["number"]:
            return (0, int(item["number"]), item["file"])
        return (1, 0, item["file"].lower())

    return sorted(items, key=sort_key)


def esc(text: str) -> str:
    return text.replace("|", "\\|")


def render(items: list[dict]) -> str:
    lines = [
        START,
        "| 编号 | 题目 | 主题 | 难度 | 日期 |",
        "|---|---|---|---|---|",
    ]
    for it in items:
        title = esc(it["title"]) or "（未命名）"
        number = it["number"] or "—"
        lines.append(
            f"| {number} | [{title}]({it['file']}) "
            f"| {esc(it['topic'])} | {esc(it['difficulty'])} | {esc(it['date'])} |"
        )
    if not items:
        lines.append("| — | 还没有题目，从 templates/problem.md 开始吧 | — | — | — |")
    lines.append(END)
    return "\n".join(lines)


def main() -> int:
    check = "--check" in sys.argv[1:]
    text = README.read_text(encoding="utf-8")

    if START not in text or END not in text:
        print(f"error: {README} 里缺少 {START} / {END} 标记", file=sys.stderr)
        return 1

    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    new_text = before + render(collect()) + after
    new_text = re.sub(r"\n{3,}", "\n\n", new_text)

    if new_text == text:
        print(f"index up to date ({len(collect())} problems)")
        return 0

    if check:
        print("error: 题目索引与 algo/*.md 不一致，请运行 `python3 scripts/build_index.py`", file=sys.stderr)
        return 1

    README.write_text(new_text, encoding="utf-8")
    print(f"index updated ({len(collect())} problems)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
