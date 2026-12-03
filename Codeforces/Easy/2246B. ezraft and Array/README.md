# 2246B. ezraft and Array

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2246/B)

## Solved On
03 Dec 2026 at 06:13 pm

You are given a single integer 𝑛.
 Construct an array of 𝑛
 distinct positive integers 𝑎1,…,𝑎𝑛
 such that for all 𝑖(1≤𝑖≤𝑛)
, 𝑎1+𝑎2+𝑎3+…+𝑎𝑛
 is divisible by 𝑎𝑖,
 or determine that no such array exists.

Input
Each test contains multiple test cases. The first line contains the number of test cases 𝑡
 (1≤𝑡≤50
). The description of the test cases follows.

The first and only line of each test case contains a single integer 𝑛(1≤𝑛≤50).

Output
For each test case, if there is no solution, output a single integer −1
.

Otherwise, output 𝑛
 integers 𝑎1,…,𝑎𝑛(1≤𝑎𝑖≤1017)
 — an array satisfying the conditions.

If there are multiple solutions, print any of them.

## My Notes / Approach:
Note
In the first test case, the condition is clearly satisfied, since 1
 is divisible by itself.

In the second test case, the output is 𝑎=[1,9,2,6].
 We have 𝑎1+𝑎2+𝑎3+𝑎4=18,
 which is divisible by all 𝑎𝑖.


