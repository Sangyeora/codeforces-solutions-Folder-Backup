# 2284A2. 15K4JR3B (Hard Version)

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2284/A2)

## Solved On
08 Dec 2026 at 07:49 pm

— Did you know if you connect Park Kultury, a point not in the northeast, and one more on a map, you'll look like an idiot?
— No, I did not know that. Is that true?

This is the hard version of the problem. The difference between the versions is that in this version, in one operation, a point coordinate changes by a power of two.

Unemployed ∗
 Angel places three points 𝐴
, 𝐵
, and 𝐶
 at the origin, and also gives you an array 𝑎
 of length 𝑛
.

You must perform exactly 𝑛
 operations. During the 𝑖
-th operation, choose one of these points and increase or decrease one of its coordinates by 2𝑎𝑖
. In other words, if the chosen point has coordinates (𝑥,𝑦)
, then in the 𝑖
-th operation you may move it to (𝑥+2𝑎𝑖,𝑦)
, (𝑥−2𝑎𝑖,𝑦)
, (𝑥,𝑦+2𝑎𝑖)
, or (𝑥,𝑦−2𝑎𝑖)
.

Unemployed ∗
 Angel asks you to find the maximum doubled area of triangle 𝐴𝐵𝐶
 after all operations are performed. As she is your idol, you cannot refuse her.

Since Unemployed ∗
 Angel is very smart, she can show that the value of interest is always an integer.

## My Notes / Approach:
Note
In the first test case, increase the 𝑥
-coordinate of 𝐵
 by 20
, then increase the 𝑦
-coordinate of 𝐶
 by 20
. After these 2
 operations, the points are 𝐴=(0,0)
, 𝐵=(1,0)
, and 𝐶=(0,1)
. The doubled area of the resulting triangle is 1
.


                  	
In the second test case, decrease the 𝑥
-coordinate of 𝐴
 by 20
, then increase the 𝑥
-coordinate of 𝐵
 by 20
, and finally increase the 𝑦
-coordinate of 𝐶
 by 21
. After these 3
 operations, the points are 𝐴=(−1,0)
, 𝐵=(1,0)
, and 𝐶=(0,2)
. The doubled area of the resulting triangle is 4
.