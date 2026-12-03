# 0001. 两数之和

- 题目：<https://leetcode.cn/problems/two-sum/>
- 难度：简单
- 主题：哈希表
- 日期：2026-12

## 思路

一次遍历。遍历到 `nums[i]` 时，先查 `target - nums[i]` 是否在哈希表里：

- 在，说明之前见过配对的数，直接返回两个下标；
- 不在，把 `nums[i]` 和它的下标存进哈希表，继续。

关键点是**先查再存**，避免同一个元素被用两次（例如 `[3, 3], target = 6` 必须返回 `[0, 1]` 而不是 `[0, 0]`）。

## 复杂度

- 时间：O(n)，每个元素进出哈希表各一次
- 空间：O(n)，最坏情况存下所有元素

## 代码

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, x in enumerate(nums):
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i
        return []
```

## 边界与易错点

- `[3, 3], 6`：先查后存，返回 `[0, 1]`
- 结果顺序不要求，但返回下标必须不同
- 数组可能含负数，不影响哈希表解法

## 同类题

- 015 三数之和：排序 + 双指针，注意去重
- 001 的变体：返回数值而非下标时，可以先排序
