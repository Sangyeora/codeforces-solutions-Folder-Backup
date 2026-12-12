# 2258A. Odd Eraser

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2258/A)

## Solved On
12 Dec 2026 at 09:33 pm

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
Note
In the first test case, the given array is [2,4,6,7,8,9,10]
.

Choosing indices [1,3,4,6,7]
 results in the removal of 𝑎4=7
 and the array [2,4,6,8,9,10]
.

Then, choosing indices [2,5,6]
 results in the removal of 𝑎5=9
 and the array [2,4,6,8,10]
. You can't get an answer greater than 2
.