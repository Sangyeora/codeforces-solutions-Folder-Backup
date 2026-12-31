# 2272A. Maximize One MEX

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2272/A)

## Solved On
31 Dec 2026 at 09:49 pm

Given an array 𝑎
 of length 𝑛
, which is a permutation of the integers 0,1,…,𝑛−1
, you can perform the following operation at most once:

Choose two distinct indices 𝑖
 and 𝑗
 (𝑖≠𝑗
), and swap the values of 𝑎𝑖
 and 𝑎𝑗
.
After performing the operation, define 𝑓𝑖=mex(𝑎1,𝑎2,…,𝑎𝑖)
. mex(𝑐)
 denotes the minimum excluded (MEX)∗
 of the collection 𝑐
.

Given an integer 𝑘
, find two indices to use in the operation above so as to maximize the 𝑘
-th largest value among 𝑓1,𝑓2,…,𝑓𝑛
. If no operation is needed, output −1
.

If there are several valid answers, you may output any of them.

∗
The minimum excluded (MEX) of a collection of integers 𝑐1,𝑐2,…,𝑐𝑘
 is defined as the smallest non-negative integer 𝑥
 which does not occur in the collection 𝑐
.

Input
Each test contains multiple test cases. The first line contains the number of test cases 𝑡
 (1≤𝑡≤50
). The description of the test cases follows.

For each test case, the first line contains two integers 𝑛
 and 𝑘
 (2≤𝑛≤100
, 1≤𝑘≤𝑛
), where 𝑛
 is the number of elements in the array 𝑎
 and 𝑘
 is the rank of the value to be maximized (with 𝑘=1
 corresponding to the largest value).

The next line contains 𝑛
 integers: 𝑎1,𝑎2,…,𝑎𝑛
. It is guaranteed that each of the values 0,1,…,𝑛−1
 appears exactly once in the array 𝑎
.

It is guaranteed that the sum of 𝑛
 over all test cases does not exceed 100
.



## My Notes / Approach:
In the first test case, no operation is needed; the 1
st largest value among 𝑓1,𝑓2,…,𝑓5
 is 𝑓5=5
. Actually, if we perform the swap operation, no matter which two indices we choose, 𝑓5
 is always the largest one, with value 5
.

In the second test case, after swapping 𝑎1
 and 𝑎3
, we get the array [1,0,2]
, and 𝑓1=0,𝑓2=2,𝑓3=3
; the 2
nd largest value among 𝑓1,𝑓2,𝑓3
 is 𝑓2=2
.