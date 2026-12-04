# 2238B.Crimson Triples

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2238/B)

## Solved On
04 Dec 2026 at 09:32 pm

After summoning the next boss — The Brain of Cthulhu, you noticed that it surrounds itself with 𝑛
 eyes, numbered from 1
 to 𝑛
. In one attack, The Brain of Cthulhu chooses a triple of eyes (not necessarily distinct) with numbers (𝑎,𝑏,𝑐)
. The triple of eyes is called crimson if and only if the following property holds:

gcd
∗
(lcm
†
(𝑎,𝑏),lcm(𝑏,𝑐))=gcd(𝑎,𝑐)
,
To defeat the boss, you want to know how many ways The Brain of Cthulhu can choose a crimson triple of eyes. The triples of eyes (𝑎1,𝑏1,𝑐1)
 and (𝑎2,𝑏2,𝑐2)
 are considered different if 𝑎1≠𝑎2
, or 𝑏1≠𝑏2
, or 𝑐1≠𝑐2
.

∗
gcd(𝑥,𝑦)
 denotes the greatest common divisor (GCD) of integers 𝑥
 and 𝑦
.

†
lcm(𝑥,𝑦)
 denotes the least common multiple (LCM) of integers 𝑥
 and 𝑦
.

## My Notes / Approach:
Note
In the first test case, there is 1
 possible crimson triple: (1,1,1)
.

In the second test case, there are 5
 possible crimson triples: (1,1,1)
, (1,1,2)
, (2,1,1)
, (2,1,2)
, (2,2,2)
.