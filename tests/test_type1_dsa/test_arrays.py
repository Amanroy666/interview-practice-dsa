"""
Test suite for Type 1 DSA Problems - Arrays and Strings

Run with: pytest tests/test_type1_dsa/test_arrays.py -v
"""

import pytest
from problems.type1_dsa.arrays_strings import (
    two_sum,
    max_subarray_sum,
    merge_sorted_arrays,
    first_unique_char,
    is_anagram,
    product_except_self,
    length_of_longest_substring,
    rotate_array,
)


class TestTwoSum:
    """Tests for Two Sum problem."""
    
    def test_basic_case(self):
        """Basic case with positive numbers."""
        result = two_sum([2, 7, 11, 15], 9)
        assert sorted(result) == [0, 1]
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        result = two_sum([-1, -2, -3, -4, -5], -8)
        assert sorted(result) == [2, 4]
    
    def test_target_at_end(self):
        """Test when solution is at the end."""
        result = two_sum([1, 2, 3, 4, 5], 9)
        assert sorted(result) == [3, 4]
    
    def test_duplicate_values(self):
        """Test with duplicate values."""
        result = two_sum([3, 3], 6)
        assert sorted(result) == [0, 1]


class TestMaxSubarraySum:
    """Tests for Maximum Subarray Sum (Kadane's Algorithm)."""
    
    def test_mixed_numbers(self):
        """Test with mixed positive and negative."""
        assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    
    def test_all_negative(self):
        """Test with all negative numbers."""
        assert max_subarray_sum([-3, -1, -4, -2]) == -1
    
    def test_all_positive(self):
        """Test with all positive numbers."""
        assert max_subarray_sum([1, 2, 3, 4]) == 10
    
    def test_single_element(self):
        """Test with single element."""
        assert max_subarray_sum([5]) == 5
        assert max_subarray_sum([-5]) == -5


class TestMergeSortedArrays:
    """Tests for Merge Sorted Arrays."""
    
    def test_basic_merge(self):
        """Basic merge of two arrays."""
        assert merge_sorted_arrays([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    
    def test_empty_first_array(self):
        """Test when first array is empty."""
        assert merge_sorted_arrays([], [1, 2, 3]) == [1, 2, 3]
    
    def test_empty_second_array(self):
        """Test when second array is empty."""
        assert merge_sorted_arrays([1, 2, 3], []) == [1, 2, 3]
    
    def test_different_lengths(self):
        """Test arrays with different lengths."""
        assert merge_sorted_arrays([1, 5], [2, 3, 4, 6, 7]) == [1, 2, 3, 4, 5, 6, 7]
    
    def test_with_duplicates(self):
        """Test arrays with duplicate values."""
        assert merge_sorted_arrays([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3]


class TestFirstUniqueChar:
    """Tests for First Non-Repeating Character."""
    
    def test_unique_at_start(self):
        """Test when unique char is at start."""
        assert first_unique_char("leetcode") == 0
    
    def test_unique_in_middle(self):
        """Test when unique char is in middle."""
        assert first_unique_char("loveleetcode") == 2
    
    def test_no_unique(self):
        """Test when no unique character exists."""
        assert first_unique_char("aabb") == -1
    
    def test_single_char(self):
        """Test with single character."""
        assert first_unique_char("a") == 0
    
    def test_all_same(self):
        """Test with all same characters."""
        assert first_unique_char("aaaaaa") == -1


class TestIsAnagram:
    """Tests for Valid Anagram."""
    
    def test_valid_anagram(self):
        """Test valid anagram."""
        assert is_anagram("anagram", "nagaram") is True
    
    def test_not_anagram(self):
        """Test non-anagram."""
        assert is_anagram("rat", "car") is False
    
    def test_different_lengths(self):
        """Test strings with different lengths."""
        assert is_anagram("a", "ab") is False
    
    def test_empty_strings(self):
        """Test empty strings."""
        assert is_anagram("", "") is True
    
    def test_same_string(self):
        """Test identical strings."""
        assert is_anagram("abc", "abc") is True


class TestProductExceptSelf:
    """Tests for Product of Array Except Self."""
    
    def test_basic_case(self):
        """Basic test case."""
        assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    
    def test_with_zero(self):
        """Test with one zero."""
        assert product_except_self([0, 1, 2, 3]) == [6, 0, 0, 0]
    
    def test_with_two_zeros(self):
        """Test with multiple zeros."""
        assert product_except_self([0, 0, 2, 3]) == [0, 0, 0, 0]
    
    def test_with_negatives(self):
        """Test with negative numbers."""
        assert product_except_self([-1, 2, -3, 4]) == [-24, 12, -8, 6]


class TestLongestSubstring:
    """Tests for Longest Substring Without Repeating Characters."""
    
    def test_basic_case(self):
        """Basic test case."""
        assert length_of_longest_substring("abcabcbb") == 3
    
    def test_all_same(self):
        """Test with all same characters."""
        assert length_of_longest_substring("bbbbb") == 1
    
    def test_all_unique(self):
        """Test with all unique characters."""
        assert length_of_longest_substring("abcdef") == 6
    
    def test_empty_string(self):
        """Test with empty string."""
        assert length_of_longest_substring("") == 0
    
    def test_with_spaces(self):
        """Test string with spaces."""
        assert length_of_longest_substring("pwwkew") == 3


class TestRotateArray:
    """Tests for Rotate Array."""
    
    def test_basic_rotation(self):
        """Basic rotation test."""
        arr = [1, 2, 3, 4, 5, 6, 7]
        rotate_array(arr, 3)
        assert arr == [5, 6, 7, 1, 2, 3, 4]
    
    def test_rotation_greater_than_length(self):
        """Test when k > array length."""
        arr = [1, 2, 3]
        rotate_array(arr, 4)
        assert arr == [3, 1, 2]
    
    def test_zero_rotation(self):
        """Test with zero rotation."""
        arr = [1, 2, 3]
        rotate_array(arr, 0)
        assert arr == [1, 2, 3]
    
    def test_full_rotation(self):
        """Test full rotation (k == length)."""
        arr = [1, 2, 3]
        rotate_array(arr, 3)
        assert arr == [1, 2, 3]
