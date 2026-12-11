# A. Creating Abbreviations

## Difficulty: Easy

## Platform: Codeforces

## Problem Link
[View Problem](https://codeforces.com/problemset/problem/2257/A)

## Solved On
11 Dec 2026 at 02:42 pm

The Beaver was given a set of words 𝑆
, which initially contained 𝑛
 words. Then he performed the following operation 𝑚
 times:

The Beaver forms a sequence of one or more words from the set 𝑆
. The same word may appear in the sequence several times. An abbreviation∗
 is formed from the resulting phrase.
Then the Beaver adds the resulting abbreviation to 𝑆
 and can now use it in subsequent operations as an ordinary word.
You are given the 𝑛
 initial words that were in the set 𝑆
, and the set of abbreviations that the Beaver formed. Determine whether the Beaver made a mistake and whether all these abbreviations could have appeared as a result of the operation described above. Note that the abbreviations did not necessarily appear in the same order in which they are given to you.

∗
The abbreviation of a sequence is the word produced by the first letters of the words in the sequence. For example, the sequence birch OAK birch redwood produces the abbreviation BOBR.

Input
Each test contains multiple test cases. The first line contains the number of test cases 𝑡
 (1≤𝑡≤500
). The description of the test cases follows.

The first line of each test case contains two integers 𝑛
 and 𝑚
 — the number of ordinary words and the number of abbreviations, respectively (1≤𝑛,𝑚≤100
).

Each of the next 𝑛
 lines contains one string 𝑤𝑖
 — an ordinary word (1≤|𝑤𝑖|≤20
).

Each of the next 𝑚
 lines contains one string 𝑎𝑖
 — an abbreviation formed by Bobr (1≤|𝑎𝑖|≤20
).

All ordinary words consist of lowercase English letters, and all abbreviations consist of uppercase English letters. In each test case, all strings 𝑤1,𝑤2,…,𝑤𝑛,𝑎1,𝑎2,…,𝑎𝑚
 are pairwise distinct.

The total length of all strings over all test cases does not exceed 50000
.

Output
For each test case, print "YES" if there exists a suitable order in which the given abbreviations could have appeared, and "NO" otherwise.

You may print each letter in any case (lowercase or uppercase). For example, the strings "yEs", "yes", "Yes", and "YES" will be accepted as a positive answer.

## My Notes / Approach:
Note
In the first test case, the order AG, BG, CG, ABC is suitable. The first three abbreviations can be created using the pairs of words apple and grand, banana and great, and cherry and good, respectively. After that, the abbreviation ABC can be created using the already created abbreviations AG, BG, and CG.

In the second test case, one can create AA using apple twice.

In the third test case, one can first create A using apple, and then create AA using apple and the already created abbreviation A.

In the fourth test case, it can be shown that the required order of creating the abbreviations does not exist.