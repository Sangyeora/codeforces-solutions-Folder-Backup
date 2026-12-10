# 2277B. Sequence Decreasing

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2277/B)

## Solved On
10 Dec 2026 at 11:22 pm

An array 𝑏
 of non-negative integers is called good if it can be turned into a non-empty array consisting only of zeros by performing the following operation any number of times (possibly zero):

choose a non-empty subarray∗
 of 𝑏
 in which all elements are positive;
decrease each element of this subarray by 1
;
choose one element of this subarray and remove it from 𝑏
, without changing the order of the remaining elements.
You are given an array 𝑎
 of 𝑛
 non-negative integers. Find the maximum length of a good subsequence†
 of 𝑎
, or report that 𝑎
 has no good subsequence.

∗
An array 𝑐
 is a subarray of an array 𝑏
 if 𝑐
 can be obtained from 𝑏
 by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

†
A sequence 𝑐
 is a subsequence of a sequence 𝑎
 if 𝑐
 can be obtained from 𝑎
 by the deletion of several (possibly, zero or all) elements from arbitrary positions.



## My Notes / Approach:
Note
In the first test case, the array 𝑎
 itself is good, since it is non-empty and consists only of zeros. Thus, the answer is 1
.

In the second test case, it can be shown that 𝑎
 has no good subsequence. Thus, the answer is 0
.