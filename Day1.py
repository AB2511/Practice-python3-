"""
LeetCode 10: Regular Expression Matching
Hard

Problem Statement:
Given an input string 's' and a pattern 'p', implement regular expression 
matching with support for '.' and '*' where:
- '.' Matches any single character.
- '*' Matches zero or more of the preceding element.

The matching should cover the entire input string (not partial).

Constraints:
1 <= s.length <= 20
1 <= p.length <= 20
"""

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # Dictionary to store results of (i, j) to avoid redundant calculations (Memoization)
        memo = {}

        def dp(i, j):
            # If we have already solved this sub-problem, return the stored result
            if (i, j) in memo:
                return memo[(i, j)]
            
            # BASE CASE:
            # If we reach the end of the pattern, the only way it matches is if 
            # we also reached the end of the string.
            if j == len(p):
                return i == len(s)

            # FIRST MATCH CHECK:
            # Check if current character of 's' matches current character of 'p'.
            # A match happens if characters are equal OR pattern has '.'
            # (We also ensure i < len(s) so we don't index out of bounds)
            first_match = i < len(s) and (p[j] == s[i] or p[j] == '.')

            # HANDLE '*' CHARACTER:
            # If the next character in the pattern is '*', we have two choices.
            if j + 1 < len(p) and p[j+1] == '*':
                # Choice 1: Ignore the '*' and the character before it (match zero times).
                # Move pattern pointer by 2 (j + 2).
                # Choice 2: If there was a first_match, consume one char from 's' (i + 1)
                # but keep the pattern pointer at 'j' to see if '*' matches more chars.
                ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
            
            else:
                # NORMAL MATCHING (No '*' involved):
                # If there's a match, move both pointers forward by 1.
                ans = first_match and dp(i + 1, j + 1)

            # Save result in memo before returning
            memo[(i, j)] = ans
            return ans

        # Start the recursion from the beginning of both string and pattern
        return dp(0, 0)
