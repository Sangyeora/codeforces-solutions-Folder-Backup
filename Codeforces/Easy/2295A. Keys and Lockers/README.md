# 2295A. Keys and Lockers

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2295/A)

## Solved On
16 Dec 2026 at 11:50 pm

Dima came to a gym, where he is offered to choose one of the 𝑛
 keys to available lockers. The key with the number 𝑖
 written on it opens the locker with number 𝑎𝑖
. Each key opens exactly one locker, and each locker has at most one key.

The lockers are arranged in blocks of three: white, blue, white. For example, consider the first 6
 lockers: locker 1
 is white, locker 2
 is blue, locker 3
 is white, locker 4
 is white again, locker 5
 is blue, and locker 6
 is white. Help Dima choose the key that opens the white locker with the smallest number.

If none of the offered keys opens a white locker, output −1
.

## My Notes / Approach:
Note
In the first test case, Dima has keys to lockers numbered 5
, 3
, 4
, 1
, and 2
. Among these lockers, numbers 1
, 3
, and 4
 are white. The smallest of these numbers is 1
, so it is the answer for the first case.

In the third test case, all lockers with available keys are blue. Therefore, there is no suitable key, and the answer is −1
.