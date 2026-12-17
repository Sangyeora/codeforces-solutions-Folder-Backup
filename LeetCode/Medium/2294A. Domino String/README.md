# 2294A. Domino String

## Difficulty: Medium

## Platform: LeetCode

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2294/A)

## Solved On
17 Dec 2026 at 10:09 pm

Yousef has a string 𝑠
 of length 𝑛
 consisting of lowercase English letters.

He can perform the following operation on 𝑠
 any number of times (possibly zero):

Choose an index 𝑖
 (1≤𝑖<|𝑠|
) such that 𝑠𝑖≠𝑠𝑖+1
, and delete the character 𝑠𝑖+1
 from the string. (After the deletion, the remaining characters concatenate).
Find the minimum possible length of the string 𝑠
 that Yousef can achieve.



## My Notes / Approach:
Note
In the first test case (𝑠="𝚊𝚋𝚊"
):

Choose 𝑖=2
 (since 𝑠2='𝚋'≠𝑠3='𝚊'
) and delete 𝑠3
. The string becomes "𝚊𝚋"
.
Choose 𝑖=1
 (since 𝑠1='𝚊'≠𝑠2='𝚋'
) and delete 𝑠2
. The string becomes "𝚊"
, which has length 1
.
In the second test case (𝑠="𝚊𝚋𝚊𝚊"
), Yousef can use 𝑠2='𝚋'
 to delete both '𝚊'
 characters to its right one by one ("𝚊𝚋𝚊𝚊"→"𝚊𝚋𝚊"→"𝚊𝚋"
), and then use 𝑠1='𝚊'
 to delete 𝑠2='𝚋'
 ("𝚊𝚋"→"𝚊"
), achieving a final length of 1
.

In the third test case (𝑠="𝚊𝚊𝚋𝚊𝚌"
), Yousef can reduce the string to "𝚊𝚊"
 of length 2
 (for example, "𝚊𝚊𝚋𝚊𝚌"→"𝚊𝚊𝚋𝚊"→"𝚊𝚊𝚋"→"𝚊𝚊"
). The first two characters "𝚊𝚊"
 are identical, so neither can ever be deleted.