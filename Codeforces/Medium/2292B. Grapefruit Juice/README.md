# 2292B. Grapefruit Juice

## Difficulty: Medium

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2292/B)

## Solved On
23 Dec 2026 at 11:09 pm

After making the sweet toast, Sunny and Aubrey turned their attention to the grapefruits that Sunny had brought for their picnic.

They have n
 grapefruits in total. The i
-th grapefruit has a taste value of ai
.

They can enjoy the grapefruits in two ways:

eat the i
-th grapefruit fresh and gain ai
 joy points;
make a glass of juice from any k
 grapefruits and drink it to gain p
 joy points.
Each grapefruit can be used only once: either eaten fresh or used to make a glass of juice. They can make any number of glasses of juice.

What is the maximum total number of joy points they can gain?

## My Notes / Approach:
In the second test case, one glass gives 100
 points. Eating all three fruits fresh gives 10+20+30=60
 points.

In the fifth test case, the friends can squeeze the fruits rated 1
 and 2
 and eat the fruit rated 9
 fresh. This gives 10+9=19
 points. Eating all three fresh would give 12
 points.

In the seventh test case, using the two fruits rated 1
 for one glass gives 5+9+9=23
 points. Making no juice gives 20
 points, and making two glasses gives 10
.