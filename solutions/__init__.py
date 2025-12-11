"""
Interview Practice Solutions

IMPORTANT: Try solving problems yourself BEFORE looking at solutions!

Contents:
- type1_dsa_solutions.py: DSA problems with algorithm explanations
- type2_complete_solutions.py: Code completion patterns
- type3_task_solutions.py: End-to-end pipeline implementations

Each solution includes:
1. Working code
2. Approach explanation
3. Interview talking points
4. Time/space complexity analysis
"""

from .type1_dsa_solutions import (
    two_sum,
    max_subarray_sum,
    merge_sorted_arrays,
    first_unique_char,
    is_anagram,
    product_except_self,
    length_of_longest_substring,
    rotate_array
)

from .type2_complete_solutions import (
    DataProcessor,
    ProcessedRecord,
    RecordBuilder
)

from .type3_task_solutions import (
    Transaction,
    User,
    EnrichedTransaction,
    TransactionLoader,
    UserLoader,
    TransactionEnricher,
    AnalyticsEngine,
    TransactionPipeline
)

__all__ = [
    # Type 1 DSA
    'two_sum',
    'max_subarray_sum', 
    'merge_sorted_arrays',
    'first_unique_char',
    'is_anagram',
    'product_except_self',
    'length_of_longest_substring',
    'rotate_array',
    
    # Type 2 Complete
    'DataProcessor',
    'ProcessedRecord',
    'RecordBuilder',
    
    # Type 3 Tasks
    'Transaction',
    'User',
    'EnrichedTransaction',
    'TransactionLoader',
    'UserLoader',
    'TransactionEnricher',
    'AnalyticsEngine',
    'TransactionPipeline'
]
