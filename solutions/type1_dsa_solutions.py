"""
TYPE 1 DSA SOLUTIONS - With Detailed Explanations

These solutions demonstrate optimal approaches with clear explanations
of the thought process - exactly what interviewers want to hear.

IMPORTANT: Try solving problems yourself first before looking here!
"""

from typing import List, Optional


# =============================================================================
# PROBLEM 1: TWO SUM
# =============================================================================
def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Find two indices whose values sum to target.
    
    APPROACH: Hash Map (Single Pass)
    --------------------------------
    Key Insight: For each number, we need (target - num). Instead of searching
    for it (O(n)), we store what we've seen in a hash map for O(1) lookup.
    
    INTERVIEW TALKING POINTS:
    1. "Brute force would be O(n²) with nested loops"
    2. "We can trade space for time using a hash map"
    3. "For each number, its complement is (target - num)"
    4. "We build the map as we go - single pass is enough"
    
    Time: O(n) - single pass through array
    Space: O(n) - hash map stores up to n elements
    """
    seen = {}  # value -> index
    
    for i, num in enumerate(nums):
        complement = target - num
        
        # Check if complement exists in what we've seen
        if complement in seen:
            return [seen[complement], i]
        
        # Store current number for future lookups
        seen[num] = i
    
    return []  # No solution found


# =============================================================================
# PROBLEM 2: MAXIMUM SUBARRAY (KADANE'S ALGORITHM)
# =============================================================================
def max_subarray_sum(nums: List[int]) -> int:
    """
    Find contiguous subarray with largest sum.
    
    APPROACH: Kadane's Algorithm
    ----------------------------
    Key Insight: At each position, we decide: should we extend the previous
    subarray or start fresh? We extend if previous sum is positive.
    
    INTERVIEW TALKING POINTS:
    1. "This is a classic DP problem - Kadane's Algorithm"
    2. "At each element, we have two choices: start new or extend"
    3. "We extend only if current_sum > 0 (it helps us)"
    4. "We track both current sum and global maximum"
    
    Visual Example: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    current_sum:     -2  1  -2  4   3  5  6   1  5
    max_sum:         -2  1   1  4   4  5  6   6  6
    
    Time: O(n) - single pass
    Space: O(1) - only two variables
    """
    if not nums:
        return 0
    
    current_sum = nums[0]  # Sum ending at current position
    max_sum = nums[0]      # Global maximum found so far
    
    for num in nums[1:]:
        # Key decision: extend previous subarray or start fresh?
        # Start fresh if previous sum was negative (it hurts us)
        current_sum = max(num, current_sum + num)
        
        # Update global maximum
        max_sum = max(max_sum, current_sum)
    
    return max_sum


# =============================================================================
# PROBLEM 3: MERGE SORTED ARRAYS
# =============================================================================
def merge_sorted_arrays(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Merge two sorted arrays into one sorted array.
    
    APPROACH: Two Pointers
    ----------------------
    Key Insight: Since both arrays are sorted, we compare elements at
    current positions and take the smaller one. This is the merge step
    of merge sort.
    
    INTERVIEW TALKING POINTS:
    1. "This is the merge step of merge sort"
    2. "Two pointers, one for each array"
    3. "Compare and take smaller element"
    4. "Handle remaining elements when one array is exhausted"
    
    Visual Example:
    arr1 = [1, 3, 5], arr2 = [2, 4, 6]
    
    Step 1: Compare 1 vs 2 → take 1, i++
    Step 2: Compare 3 vs 2 → take 2, j++
    Step 3: Compare 3 vs 4 → take 3, i++
    ... and so on
    
    Time: O(n + m) - each element visited once
    Space: O(n + m) - output array
    """
    result = []
    i, j = 0, 0
    
    # Compare elements from both arrays
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    # Add remaining elements (only one of these will execute)
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    
    return result


# =============================================================================
# PROBLEM 4: FIRST UNIQUE CHARACTER
# =============================================================================
def first_unique_char(s: str) -> int:
    """
    Find index of first non-repeating character.
    
    APPROACH: Two Pass with Counter
    -------------------------------
    Key Insight: First count all characters, then find first with count 1.
    
    INTERVIEW TALKING POINTS:
    1. "Two-pass approach: count first, then find"
    2. "Use Counter/dict for O(1) lookups"
    3. "Space is O(1) since alphabet has fixed 26 characters"
    4. "Could also use array of size 26 for slightly better constant"
    
    Time: O(n) - two passes through string
    Space: O(1) - at most 26 characters stored
    """
    from collections import Counter
    
    # First pass: count all characters
    char_count = Counter(s)
    
    # Second pass: find first character with count 1
    for i, char in enumerate(s):
        if char_count[char] == 1:
            return i
    
    return -1


# =============================================================================
# PROBLEM 5: VALID ANAGRAM
# =============================================================================
def is_anagram(s: str, t: str) -> bool:
    """
    Check if t is an anagram of s.
    
    APPROACH: Character Counting
    ----------------------------
    Key Insight: Anagrams have identical character frequencies.
    
    INTERVIEW TALKING POINTS:
    1. "Anagrams have same characters, same frequencies"
    2. "Quick length check first - early exit"
    3. "Counter comparison is clean and Pythonic"
    4. "Alternative: sort both strings and compare - O(n log n)"
    
    Time: O(n) - counting characters
    Space: O(1) - fixed alphabet size
    """
    from collections import Counter
    
    # Quick length check
    if len(s) != len(t):
        return False
    
    # Compare character frequencies
    return Counter(s) == Counter(t)


# =============================================================================
# PROBLEM 6: PRODUCT OF ARRAY EXCEPT SELF
# =============================================================================
def product_except_self(nums: List[int]) -> List[int]:
    """
    Compute product of all elements except self, without division.
    
    APPROACH: Prefix and Suffix Products
    ------------------------------------
    Key Insight: result[i] = (product of all elements before i) * 
                             (product of all elements after i)
    
    INTERVIEW TALKING POINTS:
    1. "Can't use division - need different approach"
    2. "For each position: multiply left products × right products"
    3. "First pass: compute prefix products (left to right)"
    4. "Second pass: multiply by suffix products (right to left)"
    5. "Optimize space by computing suffix on-the-fly"
    
    Visual Example: [1, 2, 3, 4]
    
    Prefix products (left):   [1, 1, 2, 6]
    Suffix products (right):  [24, 12, 4, 1]
    Result (left × right):    [24, 12, 8, 6]
    
    Time: O(n) - two passes
    Space: O(1) - output array doesn't count
    """
    n = len(nums)
    result = [1] * n
    
    # First pass: prefix products (left to right)
    # result[i] = product of all elements before i
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    
    # Second pass: multiply by suffix products (right to left)
    # Multiply result[i] by product of all elements after i
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    
    return result


# =============================================================================
# PROBLEM 7: LONGEST SUBSTRING WITHOUT REPEATING CHARACTERS
# =============================================================================
def length_of_longest_substring(s: str) -> int:
    """
    Find length of longest substring without repeating characters.
    
    APPROACH: Sliding Window with Hash Set
    --------------------------------------
    Key Insight: Maintain a window of unique characters. When we see a
    repeat, shrink window from left until the repeat is removed.
    
    INTERVIEW TALKING POINTS:
    1. "Classic sliding window problem"
    2. "Window contains only unique characters"
    3. "Expand right: add new character"
    4. "Shrink left: when we see a duplicate"
    5. "Track max window size throughout"
    
    Visual Example: "abcabcbb"
    
    Window states:
    [a]bcabcbb     → size 1
    [ab]cabcbb     → size 2
    [abc]abcbb     → size 3 (max so far)
    a[bca]bcbb     → shrink left (saw 'a'), size 3
    ab[cab]cbb     → shrink left (saw 'b'), size 3
    abc[abc]bb     → shrink left (saw 'c'), size 3
    ...
    
    Time: O(n) - each character visited at most twice
    Space: O(min(n, m)) - m is charset size
    """
    char_set = set()  # Characters in current window
    left = 0          # Left pointer of window
    max_length = 0
    
    for right in range(len(s)):
        # Shrink window until current char is not in set
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        # Add current character to window
        char_set.add(s[right])
        
        # Update maximum length
        max_length = max(max_length, right - left + 1)
    
    return max_length


# =============================================================================
# PROBLEM 8: ROTATE ARRAY
# =============================================================================
def rotate_array(nums: List[int], k: int) -> None:
    """
    Rotate array to the right by k steps, in-place.
    
    APPROACH: Three Reversals
    -------------------------
    Key Insight: Rotating right by k is same as:
    1. Reverse entire array
    2. Reverse first k elements
    3. Reverse remaining elements
    
    INTERVIEW TALKING POINTS:
    1. "Multiple approaches: extra array (O(n) space), cyclic replacements"
    2. "Optimal is three reversals - O(1) space"
    3. "Handle k > len(nums) with modulo"
    4. "Reverse is O(n) with two pointers swapping"
    
    Visual Example: [1,2,3,4,5,6,7], k=3
    
    Original:       [1, 2, 3, 4, 5, 6, 7]
    After full rev: [7, 6, 5, 4, 3, 2, 1]
    After rev k:    [5, 6, 7, 4, 3, 2, 1]
    After rev rest: [5, 6, 7, 1, 2, 3, 4] ✓
    
    Time: O(n) - three passes through array
    Space: O(1) - in-place swapping
    """
    def reverse(start: int, end: int) -> None:
        """Reverse subarray in-place using two pointers."""
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1
    
    n = len(nums)
    k = k % n  # Handle k > n
    
    if k == 0:
        return
    
    # Three reversals
    reverse(0, n - 1)      # Reverse all
    reverse(0, k - 1)      # Reverse first k
    reverse(k, n - 1)      # Reverse remaining


# =============================================================================
# BONUS: COMMON PATTERNS CHEAT SHEET
# =============================================================================
"""
PATTERN RECOGNITION FOR INTERVIEWS:

1. TWO POINTERS
   - Sorted array problems
   - Finding pairs
   - Removing duplicates
   - Container with most water
   
2. SLIDING WINDOW
   - Subarray/substring problems
   - "Maximum/minimum ... of size k"
   - "Longest/shortest with condition"
   
3. HASH MAP
   - Need O(1) lookup
   - Counting occurrences
   - Finding duplicates
   - Two sum variants
   
4. PREFIX/SUFFIX
   - "Product except self" variants
   - Running sums
   - Range queries
   
5. KADANE'S ALGORITHM
   - Maximum subarray variants
   - Stock buy/sell problems
   
6. BINARY SEARCH
   - Sorted array
   - "Find minimum/maximum that satisfies"
   - Search space problems

COMPLEXITY QUICK REFERENCE:
- Hash operations: O(1) average
- Sorting: O(n log n)
- Binary search: O(log n)
- Two pointers on sorted: O(n)
- Sliding window: O(n)
- Dynamic programming: usually O(n) or O(n²)
"""


# =============================================================================
# TEST THE SOLUTIONS
# =============================================================================
if __name__ == "__main__":
    # Run quick tests
    print("Testing solutions...")
    
    # Two Sum
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    print("✓ Two Sum")
    
    # Max Subarray
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    print("✓ Max Subarray Sum")
    
    # Merge Arrays
    assert merge_sorted_arrays([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    print("✓ Merge Sorted Arrays")
    
    # First Unique
    assert first_unique_char("leetcode") == 0
    print("✓ First Unique Character")
    
    # Anagram
    assert is_anagram("anagram", "nagaram") == True
    print("✓ Valid Anagram")
    
    # Product Except Self
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    print("✓ Product Except Self")
    
    # Longest Substring
    assert length_of_longest_substring("abcabcbb") == 3
    print("✓ Longest Substring")
    
    # Rotate Array
    nums = [1, 2, 3, 4, 5, 6, 7]
    rotate_array(nums, 3)
    assert nums == [5, 6, 7, 1, 2, 3, 4]
    print("✓ Rotate Array")
    
    print("\nAll solutions verified! ✅")
