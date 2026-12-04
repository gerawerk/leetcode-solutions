"""
Problem: 7. Reverse Integer
Difficulty: Medium
URL: https://leetcode.com/problems/reverse-integer/

Task:
Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes
the value to go outside the signed 32-bit integer range [-2^31, 2^31 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

Example 1:
Input: x = 123
Output: 321

Example 2:
Input: x = -123
Output: -321

Example 3:
Input: x = 120
Output: 21

Constraints:
- -2^31 <= x <= 2^31 - 1
"""


class Solution:
    def reverse(self, x: int) -> int:
        # Write your solution below:
        int_max = 2**31 - 1
        int_min = -2**31
        rev = 0
        sign = 1
        if x < 0:
            sign = -1
            x = -x
        while x > 0:
            rev = rev * 10 + (x % 10)
            if rev > int_max or x % 10 > 7:
                return 0
            x //= 10
            if rev < int_min or x % 10 > 8:
                return 0
        return rev * sign