"""
OOP-FOCUSED DSA PROBLEMS FOR DATA ENGINEERING INTERVIEWS

These problems are designed to demonstrate OOP concepts while solving
DSA challenges - exactly what interviewers at THG/BCT/MAANG expect.

KEY INTERVIEW INSIGHT:
Interviewers want to see:
1. Clean class design
2. Proper use of __init__, methods, properties
3. Type hints
4. Time/space complexity awareness
5. THINKING OUT LOUD (verbalize your approach!)
"""

from typing import List, Dict, Any, Optional, Generator
from collections import deque
from abc import ABC, abstractmethod


# =============================================================================
# PROBLEM 1: LRU CACHE (Very Common in Data Engineering Interviews!)
# =============================================================================
class LRUCache:
    """
    Design a Least Recently Used (LRU) Cache.
    
    INTERVIEW CONTEXT:
    "How would you implement caching for frequently accessed data?"
    This is extremely relevant for Data Engineering (Redis, database caching).
    
    Requirements:
    - get(key): Return value if exists, -1 otherwise. Mark as recently used.
    - put(key, value): Insert/update value. Evict LRU item if at capacity.
    - Both operations must be O(1)
    
    TODO: Implement using OrderedDict or doubly-linked list + hashmap
    
    Example:
        cache = LRUCache(2)  # capacity = 2
        cache.put(1, 1)
        cache.put(2, 2)
        cache.get(1)      # returns 1
        cache.put(3, 3)   # evicts key 2
        cache.get(2)      # returns -1 (not found)
    """
    
    def __init__(self, capacity: int):
        """Initialize cache with given capacity."""
        # TODO: Initialize data structures
        # Hint: Use OrderedDict from collections
        pass
    
    def get(self, key: int) -> int:
        """Get value by key. Return -1 if not found."""
        # TODO: Implement O(1) get with LRU update
        pass
    
    def put(self, key: int, value: int) -> None:
        """Insert or update key-value pair."""
        # TODO: Implement O(1) put with eviction logic
        pass


# =============================================================================
# PROBLEM 2: DATA STREAM PROCESSOR (Real-time Data Engineering)
# =============================================================================
class StreamProcessor(ABC):
    """
    Abstract base class for stream processors.
    
    INTERVIEW CONTEXT:
    "How would you design a real-time data processing system?"
    Shows understanding of:
    - Abstract classes and interfaces
    - Template method pattern
    - Stream processing concepts
    """
    
    @abstractmethod
    def process(self, record: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Process a single record. Return None to filter out."""
        pass
    
    @abstractmethod
    def get_state(self) -> Dict[str, Any]:
        """Return current processor state."""
        pass


class MovingAverageProcessor(StreamProcessor):
    """
    Calculate moving average over a window of values.
    
    INTERVIEW CONTEXT:
    "Implement a moving average calculator for real-time sensor data."
    Common in IoT, monitoring, and financial data processing.
    
    Requirements:
    - add(value): Add a value to the window
    - get_average(): Return current moving average
    - O(1) for both operations
    
    TODO: Implement using a deque (sliding window pattern)
    
    Example:
        processor = MovingAverageProcessor(window_size=3)
        processor.add(1)  # window: [1], avg = 1.0
        processor.add(2)  # window: [1, 2], avg = 1.5
        processor.add(3)  # window: [1, 2, 3], avg = 2.0
        processor.add(4)  # window: [2, 3, 4], avg = 3.0 (1 evicted)
    """
    
    def __init__(self, window_size: int):
        """Initialize with window size."""
        self.window_size = window_size
        # TODO: Initialize deque and running sum
        pass
    
    def add(self, value: float) -> None:
        """Add value to window."""
        # TODO: Add value, maintain window size, update sum
        pass
    
    def get_average(self) -> float:
        """Return current moving average."""
        # TODO: Return average in O(1)
        pass
    
    def process(self, record: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Process a record with 'value' field."""
        # TODO: Add value and return record with average
        pass
    
    def get_state(self) -> Dict[str, Any]:
        """Return current state."""
        # TODO: Return window contents and average
        pass


# =============================================================================
# PROBLEM 3: RATE LIMITER (API Gateway Pattern)
# =============================================================================
class RateLimiter:
    """
    Implement a sliding window rate limiter.
    
    INTERVIEW CONTEXT:
    "How would you implement rate limiting for an API?"
    Critical for Data Engineering APIs, prevents abuse.
    
    Requirements:
    - is_allowed(user_id): Return True if request is allowed
    - Should allow max_requests in window_seconds
    - Clean up old entries to prevent memory growth
    
    TODO: Implement using timestamp list or token bucket
    
    Example:
        limiter = RateLimiter(max_requests=5, window_seconds=60)
        limiter.is_allowed("user1")  # True (1/5 in window)
        limiter.is_allowed("user1")  # True (2/5 in window)
        # ... 3 more requests ...
        limiter.is_allowed("user1")  # False (would be 6/5)
    """
    
    def __init__(self, max_requests: int, window_seconds: int):
        """Initialize rate limiter."""
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        # TODO: Initialize data structure for tracking requests
        pass
    
    def is_allowed(self, user_id: str) -> bool:
        """Check if request is allowed for user."""
        # TODO: Implement sliding window algorithm
        pass
    
    def get_remaining(self, user_id: str) -> int:
        """Return remaining requests for user."""
        # TODO: Return remaining quota
        pass


# =============================================================================
# PROBLEM 4: TRIE (PREFIX TREE) - For Autocomplete/Search
# =============================================================================
class TrieNode:
    """Node in a Trie data structure."""
    
    def __init__(self):
        self.children: Dict[str, 'TrieNode'] = {}
        self.is_end_of_word: bool = False
        self.count: int = 0  # For frequency tracking


class Trie:
    """
    Implement a Trie (Prefix Tree) for autocomplete functionality.
    
    INTERVIEW CONTEXT:
    "Design an autocomplete system for search queries."
    Used in search engines, databases, and text processing.
    
    Requirements:
    - insert(word): Add word to trie
    - search(word): Return True if word exists
    - starts_with(prefix): Return True if any word starts with prefix
    - get_suggestions(prefix, limit): Return words starting with prefix
    
    TODO: Implement all methods
    
    Example:
        trie = Trie()
        trie.insert("apple")
        trie.insert("app")
        trie.search("apple")     # True
        trie.search("app")       # True
        trie.search("ap")        # False
        trie.starts_with("ap")   # True
        trie.get_suggestions("ap", 5)  # ["app", "apple"]
    """
    
    def __init__(self):
        """Initialize Trie with root node."""
        self.root = TrieNode()
    
    def insert(self, word: str) -> None:
        """Insert word into trie."""
        # TODO: Traverse/create nodes for each character
        pass
    
    def search(self, word: str) -> bool:
        """Return True if word exists in trie."""
        # TODO: Traverse and check is_end_of_word
        pass
    
    def starts_with(self, prefix: str) -> bool:
        """Return True if any word starts with prefix."""
        # TODO: Traverse to prefix node
        pass
    
    def get_suggestions(self, prefix: str, limit: int = 10) -> List[str]:
        """Return up to limit words starting with prefix."""
        # TODO: Find prefix node, then DFS to collect words
        pass


# =============================================================================
# PROBLEM 5: GRAPH TRAVERSAL (Data Pipeline Dependencies)
# =============================================================================
class DAGProcessor:
    """
    Process a Directed Acyclic Graph (DAG) in topological order.
    
    INTERVIEW CONTEXT:
    "How would you determine the execution order for dependent tasks?"
    Essential for Airflow DAGs, build systems, and data pipelines.
    
    Requirements:
    - add_node(node_id): Add a node
    - add_edge(from_node, to_node): Add dependency (from must run before to)
    - get_execution_order(): Return topological sort
    - detect_cycle(): Return True if cycle exists
    
    TODO: Implement using Kahn's algorithm or DFS
    
    Example:
        dag = DAGProcessor()
        dag.add_edge("extract", "transform")
        dag.add_edge("transform", "load")
        dag.add_edge("extract", "validate")
        dag.add_edge("validate", "load")
        
        dag.get_execution_order()
        # Returns: ["extract", "transform", "validate", "load"]
        # or: ["extract", "validate", "transform", "load"]
        # (both valid topological orders)
    """
    
    def __init__(self):
        """Initialize empty DAG."""
        self.graph: Dict[str, List[str]] = {}  # node -> list of dependencies
        self.in_degree: Dict[str, int] = {}    # node -> number of incoming edges
    
    def add_node(self, node_id: str) -> None:
        """Add a node to the graph."""
        # TODO: Initialize node in graph and in_degree
        pass
    
    def add_edge(self, from_node: str, to_node: str) -> None:
        """Add directed edge (from_node must complete before to_node)."""
        # TODO: Add edge and update in_degree
        pass
    
    def get_execution_order(self) -> List[str]:
        """Return topological sort of nodes."""
        # TODO: Implement Kahn's algorithm (BFS-based)
        pass
    
    def detect_cycle(self) -> bool:
        """Return True if graph contains a cycle."""
        # TODO: Check if topological sort includes all nodes
        pass


# =============================================================================
# PROBLEM 6: MIN HEAP / PRIORITY QUEUE (Top K Problems)
# =============================================================================
class TopKTracker:
    """
    Track top K elements from a data stream.
    
    INTERVIEW CONTEXT:
    "Find the top K most frequent items in a data stream."
    Common in analytics, monitoring, and recommendation systems.
    
    Requirements:
    - add(item): Add item to tracker
    - get_top_k(): Return top K items by frequency
    - Efficient for large streams (don't store everything)
    
    TODO: Implement using heap or Counter with heap
    
    Example:
        tracker = TopKTracker(k=3)
        tracker.add("apple")
        tracker.add("banana")
        tracker.add("apple")
        tracker.add("cherry")
        tracker.add("apple")
        tracker.add("banana")
        
        tracker.get_top_k()
        # Returns: [("apple", 3), ("banana", 2), ("cherry", 1)]
    """
    
    def __init__(self, k: int):
        """Initialize tracker for top K items."""
        self.k = k
        # TODO: Initialize data structure for counting
        pass
    
    def add(self, item: str) -> None:
        """Add item to tracker."""
        # TODO: Increment count for item
        pass
    
    def get_top_k(self) -> List[tuple]:
        """Return top K items as (item, count) tuples."""
        # TODO: Use heap to efficiently get top K
        pass


# =============================================================================
# PROBLEM 7: UNION-FIND (Connected Components)
# =============================================================================
class UnionFind:
    """
    Implement Union-Find (Disjoint Set Union) data structure.
    
    INTERVIEW CONTEXT:
    "How would you find connected components in a network?"
    Used in network analysis, clustering, and data deduplication.
    
    Requirements:
    - find(x): Find root of x
    - union(x, y): Merge sets containing x and y
    - connected(x, y): Check if x and y are in same set
    - Both operations should be nearly O(1) with path compression
    
    TODO: Implement with path compression and union by rank
    
    Example:
        uf = UnionFind(5)  # 5 elements: 0, 1, 2, 3, 4
        uf.union(0, 1)
        uf.union(2, 3)
        uf.connected(0, 1)  # True
        uf.connected(0, 2)  # False
        uf.union(1, 2)
        uf.connected(0, 3)  # True (0-1-2-3 connected)
    """
    
    def __init__(self, n: int):
        """Initialize n disjoint sets."""
        # TODO: Initialize parent and rank arrays
        pass
    
    def find(self, x: int) -> int:
        """Find root of x with path compression."""
        # TODO: Implement with path compression
        pass
    
    def union(self, x: int, y: int) -> bool:
        """Union sets containing x and y. Return False if already connected."""
        # TODO: Implement with union by rank
        pass
    
    def connected(self, x: int, y: int) -> bool:
        """Check if x and y are in same set."""
        # TODO: Compare roots
        pass


# =============================================================================
# PROBLEM 8: INTERVAL PROCESSING (Time-based Data)
# =============================================================================
class IntervalMerger:
    """
    Merge overlapping intervals.
    
    INTERVIEW CONTEXT:
    "Given meeting times, find the total occupied time."
    Common in scheduling, time-series data, and log analysis.
    
    Requirements:
    - add_interval(start, end): Add an interval
    - get_merged(): Return list of non-overlapping intervals
    - get_total_coverage(): Return total covered time
    
    TODO: Implement with sorting and linear scan
    
    Example:
        merger = IntervalMerger()
        merger.add_interval(1, 3)
        merger.add_interval(2, 6)
        merger.add_interval(8, 10)
        merger.add_interval(15, 18)
        
        merger.get_merged()
        # Returns: [(1, 6), (8, 10), (15, 18)]
        
        merger.get_total_coverage()
        # Returns: 12 (5 + 2 + 3)
    """
    
    def __init__(self):
        """Initialize empty interval list."""
        self.intervals: List[tuple] = []
    
    def add_interval(self, start: int, end: int) -> None:
        """Add an interval."""
        # TODO: Add interval to list
        pass
    
    def get_merged(self) -> List[tuple]:
        """Return merged non-overlapping intervals."""
        # TODO: Sort and merge overlapping intervals
        pass
    
    def get_total_coverage(self) -> int:
        """Return total time covered by intervals."""
        # TODO: Sum lengths of merged intervals
        pass


# =============================================================================
# TEST RUNNER
# =============================================================================
if __name__ == "__main__":
    print("OOP DSA Problems for Data Engineering Interviews")
    print("=" * 50)
    print("\nThese problems are designed to demonstrate:")
    print("1. Clean OOP design with classes")
    print("2. Proper use of abstract classes")
    print("3. Time/space complexity awareness")
    print("4. Real-world Data Engineering applications")
    print("\nRun tests with: pytest tests/test_oop_dsa.py -v")
    print("\nRemember: THINK OUT LOUD during interviews!")
