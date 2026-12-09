# 2258

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2258/A)

## Solved On
09 Dec 2026 at 11:22 pm

A. Odd Eraser
time limit per test1 second
memory limit per test256 megabytes
Given an array 𝑎1,𝑎2,…,𝑎𝑛
, you can apply the following operation any number of times (possibly zero):

Choose an integer 𝑘≥1
 such that 2𝑘+1≤𝑚
 and 2𝑘+1
 indices, 𝑖1,𝑖2,…,𝑖2𝑘+1
 (1≤𝑖1<𝑖2<…<𝑖2𝑘+1≤𝑚
), where 𝑚
 is the current length of the array. Then, remove the 𝑖𝑘+1
-th element from the array.
Note that after any operation, the length of the array is reduced by one, and the rest of the array is concatenated.
Let 𝑏1,𝑏2,…,𝑏𝑚
 be the remaining array after all operations.

What is the maximum possible value of gcd(𝑏1,𝑏2,…,𝑏𝑚)
, where gcd
 of an array of integers denotes the greatest common divisor (GCD) of them?



## My Notes / Approach:
Input
Each test contains multiple test cases. The first line contains the number of test cases 𝑡
 (1≤𝑡≤500
). The description of the test cases follows.

The first line of each test case contains 𝑛
 (1≤𝑛≤100
), denoting the size of the array.

The second line of each test case contains 𝑛
 integers 𝑎1,𝑎2,…,𝑎𝑛
 (1≤𝑎𝑖≤109
).

Output
For each test case, output a single integer — the maximum possible value.