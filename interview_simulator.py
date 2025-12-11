#!/usr/bin/env python3
"""
Interview Practice Simulator
Run: python interview_simulator.py
"""

TYPE1_PROBLEMS = {
    "two_sum": {
        "problem": """
Two Sum: Given nums = [2,7,11,15] and target = 9, 
return indices of two numbers that add up to target.
Expected: [0, 1]
""",
        "template": """
def two_sum(nums: list, target: int) -> list:
    # YOUR CODE HERE
    pass

# Test
print(two_sum([2,7,11,15], 9))  # Expected: [0,1]
""",
        "solution": """
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target-num], i]
        seen[num] = i
    return []
# Time: O(n), Space: O(n)
"""
    },
    "max_subarray": {
        "problem": """
Maximum Subarray (Kadane's): Given nums = [-2,1,-3,4,-1,2,1,-5,4]
Find the contiguous subarray with the largest sum.
Expected: 6 (subarray [4,-1,2,1])
""",
        "template": """
def max_subarray(nums: list) -> int:
    # YOUR CODE HERE
    pass

# Test  
print(max_subarray([-2,1,-3,4,-1,2,1,-5,4]))  # Expected: 6
""",
        "solution": """
def max_subarray(nums):
    current = max_sum = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        max_sum = max(max_sum, current)
    return max_sum
# Time: O(n), Space: O(1)
"""
    }
}

def main():
    print("\n" + "="*60)
    print("  🎯 INTERVIEW PRACTICE SIMULATOR")
    print("="*60)
    
    while True:
        print("\n[1] Two Sum (Easy)")
        print("[2] Max Subarray - Kadane's (Medium)")
        print("[3] View All Solutions")
        print("[0] Exit")
        
        choice = input("\nSelect: ").strip()
        
        if choice == "0":
            print("\n👋 Good luck with your interviews!")
            break
        elif choice == "1":
            show_problem("two_sum")
        elif choice == "2":
            show_problem("max_subarray")
        elif choice == "3":
            for name, p in TYPE1_PROBLEMS.items():
                print(f"\n--- {name.upper()} ---")
                print(p["solution"])

def show_problem(name):
    p = TYPE1_PROBLEMS[name]
    print("\n" + "="*60)
    print("PROBLEM:")
    print(p["problem"])
    print("\nTEMPLATE (copy this):")
    print(p["template"])
    
    input("\nPress Enter to see solution...")
    print("\nSOLUTION:")
    print(p["solution"])

if __name__ == "__main__":
    main()
