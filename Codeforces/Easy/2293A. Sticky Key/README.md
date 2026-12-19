# 2293A. Sticky Key

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2293/A)

## Solved On
19 Dec 2026 at 11:25 pm

Peter is typing a password consisting of 𝑛
 lowercase Latin letters. His keyboard is broken: exactly once during typing, one of the keys stuck and typed its letter twice in a row instead of once (that is, an extra letter equal to its neighbor appeared in the resulting string of length 𝑛+1
).

You are given the resulting string 𝑠
 of length 𝑛+1
. Determine how many distinct strings could have been Peter's original password before the key stuck.

## My Notes / Approach:
Note
In the first test case, the only possible original password is abc.

In the second test case, regardless of which a was duplicated, the original password was aaa.

In the third test case, the original password could be either abbb (if a stuck) or aabb (if b stuck).