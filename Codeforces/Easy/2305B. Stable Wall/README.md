# 2305B. Stable Wall

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2305/B)

## Solved On
30 Dec 2026 at 11:38 pm

Rudolph the reindeer is building a wall of width 𝑚
 using 𝑛
 layers of ice bricks. Each layer is a string of 𝑚
 characters: '#' is a brick, and '.' is an empty cell.


You may stack the layers in any order, using each layer exactly once. A layer cannot be shifted, rotated, or flipped: its cell 𝑗
 always stays in column 𝑗
. Empty layers and equal layers are allowed.

The wall is stable if every brick outside the bottom layer has a brick directly below it. Can you build a stable wall?

## My Notes / Approach:
In the first test case, one possible order from top to bottom is "...#", "#..#", "#..#", "####".

In the second test case, either order leaves the brick in the top layer without a brick directly below it.

In the third test case, the single empty layer forms a stable wall.