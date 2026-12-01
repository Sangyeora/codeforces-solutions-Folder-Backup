# 2247B. Yet Another Constructive

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2247/B)

## Solved On
01 Dec 2026 at 10:29 am

You are given three integers 𝑛, 𝑘, and 𝑚.

We call an array 𝑎
 of length 𝑛
, consisting of positive integers, good if the minimum length of a non-empty subarray∗
 of 𝑎
 whose sum is divisible by 𝑚
 equals 𝑘
.

Formally, an array 𝑎
 is good if the following conditions hold:

there exist integers 𝑙
 and 𝑟
 such that 1≤𝑙≤𝑟≤𝑛
, 𝑟−𝑙+1=𝑘
, and ∑𝑖=𝑙𝑟𝑎𝑖
 is divisible by 𝑚
;
there do not exist integers 𝑙
 and 𝑟
 such that 1≤𝑙≤𝑟≤𝑛
, 𝑟−𝑙+1<𝑘
, and ∑𝑖=𝑙𝑟𝑎𝑖
 is divisible by 𝑚
.
Find any good array 𝑎
, or determine that no such array exists.

∗
An array 𝑎
 is a subarray of an array 𝑏
 if 𝑎
 can be obtained from 𝑏
 by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

Input
Each test contains multiple test cases. The first line contains the number of test cases 𝑡
 (1≤𝑡≤104
). The description of the test cases follows.

The only line of each test case contains three integers 𝑛
, 𝑘
, and 𝑚
 (1≤𝑘≤𝑛≤2⋅105
, 1≤𝑚≤109
).

It is guaranteed that the sum of 𝑛
 over all test cases does not exceed 2⋅105
.

Output
For each test case, if an answer exists, output "YES" on the first line. On the second line, output 𝑛
 integers 𝑎1,𝑎2,…,𝑎𝑛
 (1≤𝑎𝑖≤1018
) — the array 𝑎
 satisfying the conditions of the problem. If there are multiple valid solutions, output any of them.

Otherwise, output a single line containing "NO".

You can output the answer in any case (upper or lower). For example, the strings "yEs", "yes", "Yes", and "YES" will be recognized as positive responses.

## My Notes / Approach:
Note
In the first example, one possible solution is 𝑎=[1]
. The only non-empty subarray has length 𝑘=1
, and its sum is divisible by 𝑚=1
.

In the second example, one possible solution is 𝑎=[9,17,14,23,11]
. The sum of the subarray [9,17,14]
 is 9+17+14=40
, which is divisible by 𝑚=5
. It can be shown that no non-empty subarray with fewer than 𝑘=3
 elements has a sum divisible by 5
, so this solution is valid.

In the fourth example, it can be shown that no good array 𝑎
 exists.