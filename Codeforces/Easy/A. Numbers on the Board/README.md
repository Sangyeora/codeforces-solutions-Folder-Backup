# A. Numbers on the Board

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2283/A)

## Solved On
15 Dec 2026 at 10:33 pm

All integers from 𝑙
 to 𝑟
 inclusive are written on the board, each exactly once.

We call a number on the board beautiful if it is equal to the sum of all numbers on the board, including this number itself. For example, if the numbers −4
, −1
, 2
, 3
, 5
 are written on the board, then the number 5
 is beautiful.

You may erase any numbers from the board, but at least one number must remain. Find the minimum number of numbers that need to be erased so that after that there is at least one beautiful number on the board. It is not necessary to erase any numbers if there is already a beautiful number on the board.

## My Notes / Approach:
Note
For the test cases from the statement, you should do the following:

Leave the number 0
. It is equal to the sum of all numbers on the board, so nothing needs to be erased.
Erase the numbers 2
, 3
, 4
, 5
. Only the number 6
 will remain on the board, and it will be beautiful.
Erase the numbers −4
 and −3
. Only the number −5
 will remain on the board, and it will be beautiful.
Do not erase anything. The numbers −2
, −1
, 0
, 1
, 2
 will remain on the board. Their sum is 0
, so the number 0
 is beautiful.
Do not erase anything. The numbers −2
, −1
, 0
, 1
, 2
, 3
 will remain on the board. Their sum is 3
, so the number 3
 is beautiful.
Erase the numbers 4
 and 5
. The numbers −2
, −1
, 0
, 1
, 2
, 3
 will remain on the board. Their sum is 3
, so the number 3
 is beautiful.
Erase the numbers −6
, −5
, −3
. The numbers −4
, −2
, −1
, 0
, 1
, 2
 will remain on the board. Their sum is −4
, so the number −4
 is beautiful.
Erase the numbers 1
, 2
, 3
. The numbers 0
 and 4
 will remain on the board. Their sum is 4
, so the number 4
 is beautiful.