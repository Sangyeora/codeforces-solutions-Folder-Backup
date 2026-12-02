# 1202. Smallest String With Swaps

## Difficulty: Medium

## Platform: LeetCode

## Problem Link
[View Problem](https://leetcode.com/problems/smallest-string-with-swaps/description/?envType=daily-question&envId=2026-12-02)

## Solved On
02 Dec 2026 at 10:53 pm

You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given pairs any number of times.

Return the lexicographically smallest string that s can be changed to after using the swaps.

## My Notes / Approach:
g i 保存能和位置 i 直接交换的位置,找出和 i 属于同一组的所有位置
Constraints:

1 <= s.length <= 10^5
0 <= pairs.length <= 10^5
0 <= pairs[i][0], pairs[i][1] < s.length
s only contains lower case English letters.