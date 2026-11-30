# 2255A. Hot Potatoes at the Fairy Warehouse

## Difficulty: Hard

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2255/A)

## Solved On
30 Nov 2026 at 08:56 pm

A. Hot Potatoes at the Fairy Warehouse
time limit per test2 seconds
memory limit per test256 megabytes

On a quiet afternoon at the Fairy Warehouse, Ithea gathers Chtholly, Nephren, and the other leprechauns for one last game before dinner: Hot Potatoes.

There are 2𝑛
 leprechauns sitting in a circle, numbered from 1
 to 2𝑛
 clockwise. They are divided into two teams: leprechauns with odd numbers belong to the Red Team, while those with even numbers belong to the Blue Team.

Initially, some leprechauns hold a potato. The game then lasts for 𝑘
 rounds.

At the beginning of each round, both teams know the current positions of all potatoes. Then, simultaneously, every leprechaun holding a potato does exactly one of the following:

Keep the potato, or
Pass the potato to the next leprechaun clockwise, provided that the next leprechaun does not hold a potato at the beginning of the round.
If the next leprechaun holds a potato at the beginning of the round, the current holder must keep their potato. Whether a potato can be passed depends only on the positions of the potatoes at the beginning of the round.

Under these rules, every leprechaun holds at most one potato at any time.

When all 𝑘
 rounds are over, the final bell rings. Every leprechaun still holding a potato is eliminated from the game. The score of each team is defined as the number of eliminated leprechauns on the other team. All members of each team cooperate and share all available information to maximize their team's score.

Find the scores of the Red Team and the Blue Team if both teams play optimally. It can be shown that the scores under optimal play are uniquely determined.

Input

## My Notes / Approach:
Note
In the first test case, it is optimal for leprechaun 1
 to pass the potato to leprechaun 2
 in the only round. Afterwards, only leprechaun 2
, who belongs to the Blue Team, holds a potato. Therefore, the score of the Red Team is 1
, while the score of the Blue Team is 0
.

In the second test case, it is optimal for leprechaun 4
 to pass their potato to leprechaun 1
 in the only round. Note that leprechaun 3
 cannot pass their potato to leprechaun 4
, because leprechaun 4
 already holds a potato at the beginning of the round.

Here is a demonstration for the third test case:

