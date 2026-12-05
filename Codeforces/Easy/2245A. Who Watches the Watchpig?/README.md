# 2245A. Who Watches the Watchpig?

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2245/A)

## Solved On
05 Dec 2026 at 08:21 pm

There are 𝑛
 piggies standing in a line, numbered from 1
 to 𝑛
 from left to right. Each piggy is either facing left or right.

Two piggies 𝑥
 and 𝑦
 are called a watchpig pair if 𝑥<𝑦
, 𝑥
 is facing right, and 𝑦
 is facing left.

You are given an integer 𝑘
 such that 1≤𝑘<𝑛
. A piggy is called safe if it belongs to at least 𝑘
 watchpig pairs.

Your task is to make all piggies safe. To achieve this, you can choose any number of piggies and flip their directions (changing left to right or vice versa).

Compute the minimum number of piggies you need to turn around so that every piggy becomes safe, or report that it is impossible to do so.

Input
Each test contains multiple test cases. The first line contains the number of test cases 𝑡
 (1≤𝑡≤500
). The description of the test cases follows.

The first line of each test case contains two integers 𝑛
 and 𝑘
 (1≤𝑘<𝑛≤100
), representing the number of piggies and the number of watchpig pairs a piggy needs to belong to, respectively.

The second line contains a string 𝑠
 of length 𝑛
 consisting only of the characters 𝙻
 and 𝚁
. For every 1≤𝑖≤𝑛
, if 𝑠𝑖=𝙻
, piggy 𝑖
 is facing left; otherwise, if 𝑠𝑖=𝚁
, piggy 𝑖
 is facing right.

Output
For each test case, if it is impossible to make every piggy safe, output −1
. Otherwise, output the minimum number of piggies you need to turn around so that every piggy becomes safe.



## My Notes / Approach:
Note
In the first test case, one optimal solution is to turn piggy 1
 around. Both piggy 1
 and piggy 3
 now belong to the watchpig pair (1,3)
, and piggy 2
 belongs to the watchpig pair (1,2)
. Every piggy belongs to at least 𝑘=1
 watchpig pairs, hence every piggy is safe.

In the second test case, it can be proven that it is impossible to make every piggy safe.

In the third test case, one optimal solution is to turn piggies 2
 and 5
 around. For example, piggy 2
 is now safe, as it belongs to both (2,3)
 and (2,5)
. Piggy 4
 is also safe, as it belongs to both (4,5)
 and (4,6)
. The rest of the piggies are all safe.


