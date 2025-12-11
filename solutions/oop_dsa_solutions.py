"""
OOP-FOCUSED DSA SOLUTIONS WITH INTERVIEW EXPLANATIONS

Each solution includes:
1. Working implementation
2. Time/Space complexity analysis
3. Interview talking points
4. What to say when explaining your approach
"""

from typing import List, Dict, Any, Optional
from collections import OrderedDict, deque, defaultdict, Counter
from abc import ABC, abstractmethod
import heapq
import time


# =============================================================================
# SOLUTION 1: LRU CACHE
# =============================================================================
class LRUCache:
    """
    INTERVIEW EXPLANATION:
    "I'll use an OrderedDict which maintains insertion order. 
    When we access a key, we move it to the end (most recently used).
    When we need to evict, we remove from the front (least recently used).
    Both operations are O(1) with OrderedDict."
    
    Time: O(1) for both get and put
    Space: O(capacity)
    """
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        # Move to end (mark as recently used)
        self.cache.move_to_end(key)
        return self.cache[key]
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # Update existing and move to end
            self.cache.move_to_end(key)
            self.cache[key] = value
        else:
            # Check capacity before inserting
            if len(self.cache) >= self.capacity:
                # Remove LRU item (first item)
                self.cache.popitem(last=False)
            self.cache[key] = value


# =============================================================================
# SOLUTION 2: MOVING AVERAGE PROCESSOR
# =============================================================================
class StreamProcessor(ABC):
    @abstractmethod
    def process(self, record: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        pass
    
    @abstractmethod
    def get_state(self) -> Dict[str, Any]:
        pass


class MovingAverageProcessor(StreamProcessor):
    """
    INTERVIEW EXPLANATION:
    "I use a deque for the sliding window - O(1) append and popleft.
    I maintain a running sum to avoid recalculating the sum each time.
    When window is full, I subtract the outgoing value and add the incoming."
    
    Time: O(1) for add and get_average
    Space: O(window_size)
    """
    
    def __init__(self, window_size: int):
        self.window_size = window_size
        self.window = deque()
        self.running_sum = 0.0
    
    def add(self, value: float) -> None:
        # Add new value
        self.window.append(value)
        self.running_sum += value
        
        # Remove oldest if window is full
        if len(self.window) > self.window_size:
            removed = self.window.popleft()
            self.running_sum -= removed
    
    def get_average(self) -> float:
        if not self.window:
            return 0.0
        return self.running_sum / len(self.window)
    
    def process(self, record: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if 'value' not in record:
            return None
        
        self.add(record['value'])
        return {
            **record,
            'moving_average': self.get_average()
        }
    
    def get_state(self) -> Dict[str, Any]:
        return {
            'window': list(self.window),
            'average': self.get_average(),
            'count': len(self.window)
        }


# =============================================================================
# SOLUTION 3: RATE LIMITER
# =============================================================================
class RateLimiter:
    """
    INTERVIEW EXPLANATION:
    "I use a sliding window approach with timestamps. For each user,
    I store the timestamps of their requests. When checking if allowed,
    I first remove expired timestamps, then check if under limit.
    This is more accurate than fixed windows."
    
    Time: O(n) where n is max_requests (for cleanup)
    Space: O(users * max_requests)
    """
    
    def __init__(self, max_requests: int, window_seconds: int):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests: Dict[str, deque] = defaultdict(deque)
    
    def is_allowed(self, user_id: str) -> bool:
        current_time = time.time()
        user_requests = self.requests[user_id]
        
        # Remove expired timestamps
        cutoff = current_time - self.window_seconds
        while user_requests and user_requests[0] < cutoff:
            user_requests.popleft()
        
        # Check limit
        if len(user_requests) < self.max_requests:
            user_requests.append(current_time)
            return True
        return False
    
    def get_remaining(self, user_id: str) -> int:
        current_time = time.time()
        user_requests = self.requests[user_id]
        
        # Remove expired timestamps
        cutoff = current_time - self.window_seconds
        while user_requests and user_requests[0] < cutoff:
            user_requests.popleft()
        
        return max(0, self.max_requests - len(user_requests))


# =============================================================================
# SOLUTION 4: TRIE
# =============================================================================
class TrieNode:
    def __init__(self):
        self.children: Dict[str, 'TrieNode'] = {}
        self.is_end_of_word: bool = False


class Trie:
    """
    INTERVIEW EXPLANATION:
    "A Trie is a tree where each node represents a character. The path from
    root to a node represents a prefix. This gives O(m) lookup where m is
    word length, which is faster than hash table for prefix operations.
    I use a dictionary for children to handle any character set."
    
    Time: O(m) for insert, search, starts_with where m is word length
    Space: O(total characters across all words)
    """
    
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
    
    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end_of_word
    
    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None
    
    def _find_node(self, prefix: str) -> Optional[TrieNode]:
        """Helper to find node for given prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
    
    def get_suggestions(self, prefix: str, limit: int = 10) -> List[str]:
        """Get words starting with prefix using DFS."""
        node = self._find_node(prefix)
        if not node:
            return []
        
        suggestions = []
        self._dfs_collect(node, prefix, suggestions, limit)
        return suggestions
    
    def _dfs_collect(self, node: TrieNode, current: str, 
                     results: List[str], limit: int) -> None:
        """DFS to collect words."""
        if len(results) >= limit:
            return
        
        if node.is_end_of_word:
            results.append(current)
        
        for char, child in sorted(node.children.items()):
            self._dfs_collect(child, current + char, results, limit)


# =============================================================================
# SOLUTION 5: DAG PROCESSOR
# =============================================================================
class DAGProcessor:
    """
    INTERVIEW EXPLANATION:
    "I use Kahn's algorithm for topological sort. I maintain in-degree
    (number of dependencies) for each node. Nodes with zero in-degree
    can execute immediately. When a node completes, I decrement in-degree
    of its dependents. If we can't process all nodes, there's a cycle."
    
    Time: O(V + E) where V is nodes and E is edges
    Space: O(V + E)
    """
    
    def __init__(self):
        self.graph: Dict[str, List[str]] = defaultdict(list)
        self.in_degree: Dict[str, int] = defaultdict(int)
        self.nodes: set = set()
    
    def add_node(self, node_id: str) -> None:
        self.nodes.add(node_id)
        if node_id not in self.in_degree:
            self.in_degree[node_id] = 0
    
    def add_edge(self, from_node: str, to_node: str) -> None:
        self.add_node(from_node)
        self.add_node(to_node)
        
        self.graph[from_node].append(to_node)
        self.in_degree[to_node] += 1
    
    def get_execution_order(self) -> List[str]:
        """Kahn's algorithm for topological sort."""
        # Start with nodes having no dependencies
        queue = deque([node for node in self.nodes if self.in_degree[node] == 0])
        result = []
        
        while queue:
            node = queue.popleft()
            result.append(node)
            
            # Reduce in-degree of dependent nodes
            for dependent in self.graph[node]:
                self.in_degree[dependent] -= 1
                if self.in_degree[dependent] == 0:
                    queue.append(dependent)
        
        # Restore in_degree for future calls
        for from_node in self.graph:
            for to_node in self.graph[from_node]:
                self.in_degree[to_node] += 1
        
        return result if len(result) == len(self.nodes) else []
    
    def detect_cycle(self) -> bool:
        """If topological sort doesn't include all nodes, there's a cycle."""
        return len(self.get_execution_order()) != len(self.nodes)


# =============================================================================
# SOLUTION 6: TOP K TRACKER
# =============================================================================
class TopKTracker:
    """
    INTERVIEW EXPLANATION:
    "I use a Counter to track frequencies, which is O(1) for updates.
    For get_top_k, I use heapq.nlargest which is O(n log k) - more
    efficient than sorting everything when k << n. For streaming with
    very high cardinality, I might use a min-heap of size k."
    
    Time: O(1) for add, O(n log k) for get_top_k
    Space: O(unique items)
    """
    
    def __init__(self, k: int):
        self.k = k
        self.counts = Counter()
    
    def add(self, item: str) -> None:
        self.counts[item] += 1
    
    def get_top_k(self) -> List[tuple]:
        return self.counts.most_common(self.k)


# =============================================================================
# SOLUTION 7: UNION-FIND
# =============================================================================
class UnionFind:
    """
    INTERVIEW EXPLANATION:
    "I use path compression in find() - making nodes point directly to root.
    I use union by rank - attaching smaller tree under larger tree.
    Together these optimizations give nearly O(1) amortized time for
    both find and union operations."
    
    Time: O(α(n)) ≈ O(1) amortized (α is inverse Ackermann function)
    Space: O(n)
    """
    
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x: int) -> int:
        """Find with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]
    
    def union(self, x: int, y: int) -> bool:
        """Union by rank. Return False if already connected."""
        root_x, root_y = self.find(x), self.find(y)
        
        if root_x == root_y:
            return False  # Already connected
        
        # Union by rank - attach smaller tree under larger tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True
    
    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


# =============================================================================
# SOLUTION 8: INTERVAL MERGER
# =============================================================================
class IntervalMerger:
    """
    INTERVIEW EXPLANATION:
    "I sort intervals by start time, then scan through them. If current
    interval overlaps with the last merged interval, I extend it.
    Otherwise, I start a new interval. This is the standard approach
    for interval problems."
    
    Time: O(n log n) due to sorting
    Space: O(n) for storing intervals
    """
    
    def __init__(self):
        self.intervals: List[tuple] = []
    
    def add_interval(self, start: int, end: int) -> None:
        self.intervals.append((start, end))
    
    def get_merged(self) -> List[tuple]:
        if not self.intervals:
            return []
        
        # Sort by start time
        sorted_intervals = sorted(self.intervals)
        merged = [sorted_intervals[0]]
        
        for start, end in sorted_intervals[1:]:
            last_start, last_end = merged[-1]
            
            if start <= last_end:  # Overlapping
                # Extend the last interval
                merged[-1] = (last_start, max(last_end, end))
            else:  # Non-overlapping
                merged.append((start, end))
        
        return merged
    
    def get_total_coverage(self) -> int:
        merged = self.get_merged()
        return sum(end - start for start, end in merged)


# =============================================================================
# TEST ALL SOLUTIONS
# =============================================================================
if __name__ == "__main__":
    print("Testing OOP DSA Solutions\n" + "=" * 50)
    
    # Test LRU Cache
    print("\n1. LRU Cache")
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # Evicts key 2
    assert cache.get(2) == -1
    print("   ✓ LRU Cache works correctly")
    
    # Test Moving Average
    print("\n2. Moving Average Processor")
    processor = MovingAverageProcessor(window_size=3)
    processor.add(1)
    processor.add(2)
    processor.add(3)
    assert processor.get_average() == 2.0
    processor.add(4)  # Window: [2, 3, 4]
    assert processor.get_average() == 3.0
    print("   ✓ Moving Average works correctly")
    
    # Test Rate Limiter
    print("\n3. Rate Limiter")
    limiter = RateLimiter(max_requests=3, window_seconds=60)
    assert limiter.is_allowed("user1") == True
    assert limiter.is_allowed("user1") == True
    assert limiter.is_allowed("user1") == True
    assert limiter.is_allowed("user1") == False  # Over limit
    print("   ✓ Rate Limiter works correctly")
    
    # Test Trie
    print("\n4. Trie")
    trie = Trie()
    trie.insert("apple")
    trie.insert("app")
    trie.insert("application")
    assert trie.search("apple") == True
    assert trie.search("app") == True
    assert trie.search("ap") == False
    assert trie.starts_with("app") == True
    suggestions = trie.get_suggestions("app", 5)
    assert "apple" in suggestions
    print("   ✓ Trie works correctly")
    
    # Test DAG Processor
    print("\n5. DAG Processor")
    dag = DAGProcessor()
    dag.add_edge("extract", "transform")
    dag.add_edge("transform", "load")
    dag.add_edge("extract", "validate")
    dag.add_edge("validate", "load")
    order = dag.get_execution_order()
    assert order.index("extract") < order.index("transform")
    assert order.index("transform") < order.index("load")
    assert dag.detect_cycle() == False
    print("   ✓ DAG Processor works correctly")
    
    # Test Top K Tracker
    print("\n6. Top K Tracker")
    tracker = TopKTracker(k=2)
    for _ in range(3): tracker.add("apple")
    for _ in range(2): tracker.add("banana")
    tracker.add("cherry")
    top_k = tracker.get_top_k()
    assert top_k[0] == ("apple", 3)
    assert top_k[1] == ("banana", 2)
    print("   ✓ Top K Tracker works correctly")
    
    # Test Union-Find
    print("\n7. Union-Find")
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(2, 3)
    assert uf.connected(0, 1) == True
    assert uf.connected(0, 2) == False
    uf.union(1, 2)
    assert uf.connected(0, 3) == True
    print("   ✓ Union-Find works correctly")
    
    # Test Interval Merger
    print("\n8. Interval Merger")
    merger = IntervalMerger()
    merger.add_interval(1, 3)
    merger.add_interval(2, 6)
    merger.add_interval(8, 10)
    merger.add_interval(15, 18)
    merged = merger.get_merged()
    assert merged == [(1, 6), (8, 10), (15, 18)]
    assert merger.get_total_coverage() == 12
    print("   ✓ Interval Merger works correctly")
    
    print("\n" + "=" * 50)
    print("✅ All OOP DSA Solutions Verified!")
    print("\nInterview Tip: Always explain your approach BEFORE coding!")
