# 26. Remove Duplicates from Sorted Array

## Difficulty: Easy

## Platform: LeetCode

## Problem Link
[View Problem](https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/)

## Solved On
29 Dec 2026 at 06:27 pm

You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

Your task is to:

Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
Return k.
Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.

Custom Judge:

The judge will test your solution with the following code:

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
If all assertions pass, then your solution will be accepted.

## My Notes / Approach:
1 <= nums.length <= 3 * 104
-100 <= nums[i] <= 100
nums is sorted in non-decreasing order.