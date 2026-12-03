# coding-notes

许嘉璐的编程与学习记录，持续更新。

- 刷题记录：[algo/](algo/)（按主题归档，每题一篇，记录思路而不只是答案）
- 专题总结：[notes/](notes/)（数据结构、算法套路、语言细节）
- 个人记录：[journal/](journal/)（阶段复盘、项目日志、想法）

## 现在

- 已收录题目：1 题（[两数之和](algo/0001-two-sum.md)）
- 最近更新：2026-12

## 约定

1. 一题一文件：`algo/<四位数编号>-<英文短名>.md`，例如 `0001-two-sum.md`。
2. 每篇开头写清：题目链接、思路一句话、时间/空间复杂度。
3. 代码可运行，边界情况自己先测一遍再提交。
4. 同一个套路的题，在 `notes/` 里补一篇总结，互相引用。

## 本地使用

```bash
# 1. 写新题解
cp templates/problem.md algo/0002-add-two-numbers.md

# 2. 重新生成索引
python3 scripts/build_index.py

# 3. 自检（字段、章节、代码块、本地链接）
python3 scripts/check_notes.py

# 4. 提交
git add -A
git commit -m "add: 0002 两数相加"
git push
```

## 脚本与 CI

| 命令 | 作用 |
|---|---|
| `python3 scripts/build_index.py` | 扫描 `algo/*.md` 元信息，重写 `algo/README.md` 的索引表 |
| `python3 scripts/build_index.py --check` | 只检查索引是否最新（不一致时退出码 1） |
| `python3 scripts/check_notes.py` | 检查必填字段、`## 思路`/`## 代码` 章节、代码块、本地链接 |

每次 push 或 PR，GitHub Actions 会跑这两项检查；索引忘了更新或题解缺字段，CI 会直接标红。
