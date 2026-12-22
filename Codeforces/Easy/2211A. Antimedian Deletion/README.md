# 2211A. Antimedian Deletion

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2211/A)

## Solved On
22 Dec 2026 at 10:47 pm

You are given a permutation∗
 p
 of size n
. You may perform the following operation any number of times:

Choose a subarray†
 of size 3
. Then, delete either the smallest or largest element within it.
For example, for the permutation [2,4,5,3,1]
, you may choose the subarray [2,4,5,3,1]
. Since 5=max(2,4,5)
. you can delete 5
 to obtain the array [2,4,3,1]
. You may also choose to delete 2
 instead as 2=min(2,4,5)
.

For each i
 from 1
 to n
, find the minimum length of an obtainable array that contains the number pi
. Note that this problem is to be solved independently for each i
.

∗
A permutation of length n
 is an array consisting of n
 distinct integers from 1
 to n
 in arbitrary order. For example, [2,3,1,5,4]
 is a permutation, but [1,2,2]
 is not a permutation (2
 appears twice in the array), and [1,3,4]
 is also not a permutation (n=3
 but there is 4
 in the array).

†
An array a
 is a subarray of an array b
 if a
 can be obtained from b
 by the deletion of several (possibly, zero or all) elements from the beginning and several (possibly, zero or all) elements from the end.

## My Notes / Approach:
In the first example, we cannot perform any operations as the size of the array is only 1<3
.

In the second example, for i=2
, we can choose the subarray [2,1,3]
, and delete the largest number 3
 to obtain the array [2,1]
. It can be shown that 2
 is the minimum length of any reachable array that contains a2=1
.