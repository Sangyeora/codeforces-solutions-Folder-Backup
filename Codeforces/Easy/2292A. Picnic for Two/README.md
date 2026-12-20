# 2292A. Picnic for Two

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2292/A)

## Solved On
20 Dec 2026 at 10:45 pm

Sunny and Aubrey decided to spend the day together and have a picnic. They started their morning by preparing a dessert and baked a large, round sweet toast, pre-cut into 𝑙
 equal slices numbered from 0
 to 𝑙−1
 in clockwise order.

The friends decided to decorate it with fresh berries:

Aubrey is in charge of strawberries. She places one berry every 𝑎
 slices, starting from slice 0
 (that is, at positions 0,𝑎mod𝑙,2𝑎mod𝑙,…
), until she returns to an already visited slice.
Sunny is in charge of blueberries. He places one berry every 𝑏
 slices, starting from slice 0
 (that is, at positions 0,𝑏mod𝑙,2𝑏mod𝑙,…
), until his placement cycle repeats as well.
A slice of toast is considered ideal if it ends up with both a strawberry and a blueberry on it. Count the total number of ideal slices on the toast.

## My Notes / Approach:
In the first test case the strawberries are on slices 0,2,4
, and the blueberries are on slices 0,3
. Only slice 0
 has both berries.

In the second test case Aubrey visits slices 0,4,8,2,6
. With a step of 7
, Sunny visits slices 0,7,4,1,8,5,2,9,6,3
. All five slices on which Aubrey placed a strawberry receive both berries.

In the fourth test case, the steps 10
 and 21
 are equivalent to steps 2
 and 1
 modulo 4
. Both berries appear on slices 0
 and 2
.