#!/usr/bin/env python3
"""检查题解文件的完整性：必填字段、必要章节、代码块、本地链接。

用法：
    python3 scripts/check_notes.py
退出码 0 表示通过，1 表示有问题。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALGO = ROOT / "algo"
REQUIRED_FIELDS = ["题目", "难度", "主题"]
REQUIRED_SECTIONS = ["思路", "代码"]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^```", re.M)


def check_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems: list[str] = []
    rel = path.relative_to(ROOT)

    if not re.search(r"^#\s+\S", text, re.M):
        problems.append(f"{rel}: 缺少一级标题（# 0001. 题目名）")

    for field in REQUIRED_FIELDS:
        if not re.search(rf"^[-*]\s*{field}\s*[：:]\s*\S", text, re.M):
            problems.append(f"{rel}: 缺少字段「{field}」")

    for section in REQUIRED_SECTIONS:
        if not re.search(rf"^##\s+{section}\s*$", text, re.M):
            problems.append(f"{rel}: 缺少章节「## {section}」")

    if len(FENCE_RE.findall(text)) < 2:
        problems.append(f"{rel}: 没有代码块")

    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_path = target.split("#", 1)[0]
        if not target_path:
            continue
        if not (path.parent / target_path).exists():
            problems.append(f"{rel}: 本地链接失效 -> {target}")

    return problems


def main() -> int:
    problems: list[str] = []
    files = [p for p in sorted(ALGO.glob("*.md")) if p.name != "README.md"]
    for path in files:
        problems.extend(check_file(path))

    if problems:
        print("检查未通过：", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        return 1

    print(f"ok: {len(files)} 篇题解检查通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
