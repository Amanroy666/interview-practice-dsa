"""
TYPE 1: DSA Interview Problems - Arrays and Strings
====================================================

Instructions:
1. Implement each function following the docstring requirements
2. Analyze time and space complexity
3. Run tests: pytest tests/test_type1_dsa/test_arrays.py -v

Tips for Interview:
- Always ask clarifying questions
- Start with brute force, then optimize
- Talk through your approach before coding
"""

from typing import List, Optional, Tuple


# ============================================================
# PROBLEM 1: Two Sum (Easy)
# ============================================================
def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Find two numbers in the array that add up to target.
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        List containing indices of the two numbers
        
    Example:
        >>> two_sum([2, 7, 11, 15], 9)
        [0, 1]  # Because nums[0] + nums[1] = 2 + 7 = 9
        
    Constraints:
        - Each input has exactly one solution
        - You may not use the same element twice
        
    TODO: Implement this function
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(n)
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 2: Maximum Subarray Sum (Medium)
# ============================================================
def max_subarray_sum(nums: List[int]) -> int:
    """
    Find the contiguous subarray with the largest sum.
    
    Args:
        nums: List of integers (can include negatives)
        
    Returns:
        Maximum sum of any contiguous subarray
        
    Example:
        >>> max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])
        6  # Subarray [4, -1, 2, 1] has the largest sum
        
    TODO: Implement using Kadane's Algorithm
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(1)
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 3: Merge Sorted Arrays (Easy)
# ============================================================
def merge_sorted_arrays(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Merge two sorted arrays into one sorted array.
    
    Args:
        arr1: First sorted array
        arr2: Second sorted array
        
    Returns:
        Merged sorted array
        
    Example:
        >>> merge_sorted_arrays([1, 3, 5], [2, 4, 6])
        [1, 2, 3, 4, 5, 6]
        
    TODO: Implement using two-pointer technique
    Expected Time Complexity: O(n + m)
    Expected Space Complexity: O(n + m)
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 4: First Non-Repeating Character (Easy)
# ============================================================
def first_unique_char(s: str) -> int:
    """
    Find the index of the first non-repeating character.
    
    Args:
        s: Input string (lowercase letters only)
        
    Returns:
        Index of first unique character, or -1 if none exists
        
    Example:
        >>> first_unique_char("leetcode")
        0  # 'l' is the first unique character
        >>> first_unique_char("aabb")
        -1  # No unique character
        
    TODO: Implement this function
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(1) - at most 26 lowercase letters
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 5: Valid Anagram (Easy)
# ============================================================
def is_anagram(s: str, t: str) -> bool:
    """
    Determine if t is an anagram of s.
    
    Args:
        s: First string
        t: Second string
        
    Returns:
        True if t is an anagram of s, False otherwise
        
    Example:
        >>> is_anagram("anagram", "nagaram")
        True
        >>> is_anagram("rat", "car")
        False
        
    TODO: Implement this function
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(1) - at most 26 letters
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 6: Product of Array Except Self (Medium)
# ============================================================
def product_except_self(nums: List[int]) -> List[int]:
    """
    Return an array where each element is the product of all 
    other elements in the input array.
    
    Args:
        nums: List of integers
        
    Returns:
        List where output[i] = product of all nums except nums[i]
        
    Example:
        >>> product_except_self([1, 2, 3, 4])
        [24, 12, 8, 6]
        
    Constraints:
        - Do NOT use division
        - Must be O(n) time
        
    TODO: Implement using prefix and suffix products
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(1) - excluding output array
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 7: Longest Substring Without Repeating (Medium)
# ============================================================
def length_of_longest_substring(s: str) -> int:
    """
    Find the length of the longest substring without repeating characters.
    
    Args:
        s: Input string
        
    Returns:
        Length of longest substring without repeating chars
        
    Example:
        >>> length_of_longest_substring("abcabcbb")
        3  # "abc" is the longest
        >>> length_of_longest_substring("bbbbb")
        1  # "b" is the longest
        
    TODO: Implement using sliding window technique
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(min(m, n)) where m is charset size
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PROBLEM 8: Rotate Array (Medium)
# ============================================================
def rotate_array(nums: List[int], k: int) -> None:
    """
    Rotate the array to the right by k steps IN-PLACE.
    
    Args:
        nums: List of integers (modified in place)
        k: Number of steps to rotate
        
    Example:
        >>> arr = [1, 2, 3, 4, 5, 6, 7]
        >>> rotate_array(arr, 3)
        >>> arr
        [5, 6, 7, 1, 2, 3, 4]
        
    TODO: Implement using reversal algorithm
    Expected Time Complexity: O(n)
    Expected Space Complexity: O(1)
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    # Quick test area - you can run this file directly
    print("Testing Two Sum...")
    result = two_sum([2, 7, 11, 15], 9)
    print(f"Result: {result}, Expected: [0, 1]")
    
    print("\nTesting Max Subarray Sum...")
    result = max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    print(f"Result: {result}, Expected: 6")
