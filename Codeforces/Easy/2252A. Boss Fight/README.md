# 2252A. Boss Fight

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2252/A)

## Solved On
07 Dec 2026 at 11:26 pm

You are fighting a boss with an unknown amount of health. You have a sequence of 𝑛
 spell cards, where the 𝑖
-th card deals 𝑎𝑖
 damage. You can rearrange your hand and play the cards in any order you choose.

The boss has an adaptive shield. If you ever play two cards in a row that deal the exact same amount of damage, the shield permanently activates. The card that triggers the shield still deals its normal damage, but all subsequent cards you play will deal 0
 damage.

Find the maximum total health the boss can have such that you will defeat him if you arrange and play your cards optimally.

## My Notes / Approach:
Note
In the first test case, you have only 1
 card. You play it, dealing 100
 damage.

In the second test case, you can arrange your hand as [10,5,10,10]
. You play the first 10. Then you play the 5. Then you play the second 10. Then you play the final 10. Because you played two 10s in a row, the shield activates. However, the card that triggers the shield still deals its normal damage. The total damage dealt is 10+5+10+10=35
.

In the third test case, all cards are distinct. You can simply play them in any order to deal the sum of their damage: 1+2+3+4+5=15
.

In the fourth test case, all 6
 cards deal exactly 7 damage. No matter what order you play them in, your second card will be identical to your first. The second card will trigger the shield and deal its normal damage, but the remaining 4
 cards will deal 0
 damage. The total damage dealt is 7+7=14
.