"""
LeetCode 22: Generate Parentheses
Medium

Problem Statement:
Given n pairs of parentheses, write a function to generate all combinations 
of well-formed parentheses.

Example 1:
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

Constraints:
1 <= n <= 8
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        # Result list to store all valid combinations
        res = []
        
        def backtrack(current_str, open_count, close_count):
            """
            A helper function to explore all possible parentheses combinations.
            :param current_str: The string built so far
            :param open_count: Number of '(' used
            :param close_count: Number of ')' used
            """
            
            # BASE CASE:
            # If the current string length equals 2 * n, we have used all 
            # available parentheses (n pairs).
            if len(current_str) == 2 * n:
                res.append(current_str)
                return
            
            # RULE 1:
            # We can add an opening parenthesis '(' if we haven't used all 'n' of them.
            if open_count < n:
                backtrack(current_str + "(", open_count + 1, close_count)
            
            # RULE 2:
            # We can only add a closing parenthesis ')' if it won't break the balance.
            # This is only possible if there are more opening parentheses than 
            # closing ones currently in the string.
            if close_count < open_count:
                backtrack(current_str + ")", open_count, close_count + 1)
        
        # Start the recursion with an empty string and zero counts
        backtrack("", 0, 0)
        
        return res
