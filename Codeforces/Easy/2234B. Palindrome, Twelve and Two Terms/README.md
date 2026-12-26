# 2234B. Palindrome, Twelve and Two Terms

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2234/B)

## Solved On
26 Dec 2026 at 11:02 pm

You are given a positive integer n
. A pair of non-negative integers a,b
 is called beautiful if the following conditions hold:

a+b=n
.
The number a
 is a palindrome.∗
The number b
 is divisible by 12
.
You need to find a beautiful pair or report that it does not exist.

∗
A number is called a palindrome if and only if it remains the same when its digits (in decimal notation) are written in reverse order. For example, the numbers 12321, 6776, 5, 0
 are palindromes, while the numbers 123
 and 69
 — are not.

## My Notes / Approach:
In the first test case, a=1
 is a palindrome, and b=0
 is divisible by 12
, and a+b=1=n
, so the answer satisfies the condition.

In the second test case, it can be shown that no pair a,b
 is suitable.

In the third test case, a=262
 is a palindrome, and b=48
 is divisible by 12
, and a+b=310=n
, so the answer satisfies the condition.