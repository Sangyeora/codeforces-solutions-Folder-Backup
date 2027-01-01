# 2301A. Deletion Game

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2301/A)

## Solved On
01 Jan 2027 at 11:59 pm

Daniel has written 𝑛
 distinct positive integers 𝑎1,𝑎2,…,𝑎𝑛
 on the board.

Daniel may perform a sequence of operations. In each operation, he chooses two integers 𝑥
 and 𝑦
 such that 𝑥
, 𝑦
, and 𝑥+𝑦
 are all currently written on the board. He then erases 𝑥+𝑦
 from the board. Note that Daniel is allowed to choose the same integer for both 𝑥
 and 𝑦
, even though it appears only once on the board.

For example, if the integers 2
, 4
, and 6
 are written on the board, Daniel may first choose 𝑥=2
 and 𝑦=4
 to erase 6
. He may then choose 𝑥=𝑦=2
 to erase 4
.

Daniel doesn't like integers, so he wants to erase as many of them as possible. How many integers can he erase if he performs the operations optimally?

## My Notes / Approach:
In the first test case, Daniel can choose 𝑥=10
 and 𝑦=10
, which erases 20
. He is left with the integer 10
, which he can't erase. It can be shown that it is impossible to erase more than 1
 integer.

In the second test case, Daniel can't erase anything.

In the third test case, one possible sequence of operations is:

Choose 𝑥=2
, 𝑦=5
, which erases 7
. He is left with the integers 2,5,4,9
.
Choose 𝑥=5
, 𝑦=4
, which erases 9
. He is left with the integers 2,5,4
.
Choose 𝑥=2
, 𝑦=2
, which erases 4
. He is left with the integers 2,5
, and he cannot erase anything else.
It can be shown that it is impossible to erase more than 3
 integers.

99
