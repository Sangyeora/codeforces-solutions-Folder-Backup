# 2254B.Evanescent

## Difficulty: Medium

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2254/B)

## Solved On
29 Nov 2026 at 10:19 pm

B. Evanescent
time limit per test2 seconds
memory limit per test256 megabytes
Let 𝑓(𝑠)
 be the compressed version of a string 𝑠
, formed by replacing every maximal contiguous block of identical characters with a single copy of that character. For example, 𝑓(
"aabbcc") = 
"abc".

Let |𝑠|
 denote the length of a string 𝑠
. Following this, |𝑓(𝑠)|
 denotes the length of the compressed string. For example:

|𝑓(
"aabbcc")|=
 |
"abc"|
 =3
If the string is empty, its length is 0
.
Yousef has given you a string 𝑠
 consisting of 𝑛
 lowercase Latin letters. You must delete exactly one character 𝑠𝑖
 (2≤𝑖≤𝑛−1) to form a new string 𝑠′
, and then find the minimum possible value of |𝑓(𝑠′)|
.

Note that you cannot delete 𝑠1
 or 𝑠𝑛
.

## My Notes / Approach:
nput
The first line contains an integer 𝑡
 (1≤𝑡≤104
) — the number of test cases.

The first line of each test case contains an integer 𝑛
 (3≤𝑛≤2⋅105
) — the length of the string.

The second line of each test case contains a string 𝑠
 (|𝑠|=𝑛
), consisting of lowercase Latin letters.

It is guaranteed that the sum of 𝑛
 over all test cases does not exceed 2⋅105
.

Output
For each test case, output a single integer — the minimum possible length of the resulting compressed string after deleting one character.

Note
In the first test case, we can only delete the character 𝑠2=
 'b', producing a string 𝑠′=
 "ab", with |𝑓(𝑠′)|=2
. Therefore, 2
 is the minimum length achievable.

In the fourth test case, we can delete the character 𝑠2=
 'b'. The resulting string is 𝑠′=
 "aaa" with 𝑓(𝑠′)=
 "a", so |𝑓(𝑠′)|=1
.

In the sixth test case, deleting any valid character results in 𝑓(𝑠′)=
 "e" and |𝑓(𝑠′)|=1
.

In the eighth test case, we can delete the character 𝑠4=
 'c'. The resulting string is 𝑠′=
 "abaaba" with 𝑓(𝑠′)=
 "ababa" and |𝑓(𝑠′)|=5
.


99
