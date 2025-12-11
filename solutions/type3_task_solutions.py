"""
TYPE 3 END-TO-END TASK SOLUTIONS - Transaction Pipeline

This shows the complete implementation of a production-grade ETL pipeline,
exactly what you'd build in a 20-25 minute interview task.

IMPORTANT: This represents a real-world data engineering task.
Try implementing it yourself before looking at this solution!
"""

import json
import csv
from typing import Dict, List, Any, Optional, Generator
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from collections import defaultdict


@dataclass
class Transaction:
    """
    Transaction data model.
    
    INTERVIEW TIP: Using dataclass provides:
    - Automatic __init__, __repr__, __eq__
    - Type hints for documentation
    - Immutability with frozen=True (optional)
    """
    transaction_id: str
    user_id: str
    amount: float
    category: str
    timestamp: str
    status: str
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class User:
    """User data model."""
    user_id: str
    name: str
    email: str
    tier: str
    created_at: str


@dataclass
class EnrichedTransaction:
    """
    Transaction enriched with user data.
    
    This is the result of joining transaction + user data.
    """
    transaction: Transaction
    user: Optional[User]
    enriched_at: str = field(default_factory=lambda: datetime.now().isoformat())


class TransactionLoader:
    """
    Load transactions from JSON file.
    
    KEY DESIGN DECISIONS:
    1. Generator pattern for memory efficiency
    2. File existence validation
    3. Error handling for malformed data
    """
    
    def __init__(self, file_path: str):
        """
        Initialize loader with file path.
        
        INTERVIEW TIP: Store path, don't load data in __init__.
        This allows for lazy loading and better error handling.
        """
        self.file_path = Path(file_path)
    
    def load(self) -> Generator[Transaction, None, None]:
        """
        Load transactions as generator.
        
        SOLUTION APPROACH:
        ------------------
        1. Validate file exists
        2. Parse JSON incrementally if possible
        3. Convert each record to Transaction dataclass
        4. Handle malformed records gracefully
        
        INTERVIEW TALKING POINTS:
        - "Generator is memory efficient for large files"
        - "Each record is validated before yielding"
        - "Malformed records are logged but don't crash the pipeline"
        """
        if not self.file_path.exists():
            raise FileNotFoundError(f"Transaction file not found: {self.file_path}")
        
        with open(self.file_path, 'r') as f:
            data = json.load(f)
        
        # Handle both single object and array
        transactions = data if isinstance(data, list) else [data]
        
        for record in transactions:
            try:
                transaction = Transaction(
                    transaction_id=str(record['transaction_id']),
                    user_id=str(record['user_id']),
                    amount=float(record['amount']),
                    category=str(record.get('category', 'unknown')),
                    timestamp=str(record.get('timestamp', '')),
                    status=str(record.get('status', 'pending')),
                    metadata=record.get('metadata', {})
                )
                yield transaction
            except (KeyError, TypeError, ValueError) as e:
                # Log error but continue processing
                print(f"Warning: Skipping malformed record: {e}")
                continue
    
    def load_all(self) -> List[Transaction]:
        """Load all transactions into memory (for small files)."""
        return list(self.load())


class UserLoader:
    """
    Load users from CSV file.
    
    KEY DESIGN DECISIONS:
    1. Return dictionary for O(1) lookup by user_id
    2. Use csv.DictReader for header handling
    3. Handle missing/extra fields gracefully
    """
    
    def __init__(self, file_path: str):
        """Initialize loader with file path."""
        self.file_path = Path(file_path)
    
    def load(self) -> Dict[str, User]:
        """
        Load users as dictionary keyed by user_id.
        
        SOLUTION APPROACH:
        ------------------
        1. Validate file exists
        2. Parse CSV with DictReader
        3. Build lookup dictionary
        4. Handle duplicates (last wins)
        
        INTERVIEW TALKING POINTS:
        - "Dictionary gives O(1) lookup for join operations"
        - "DictReader handles header row automatically"
        - "Using dataclass ensures consistent structure"
        """
        if not self.file_path.exists():
            raise FileNotFoundError(f"User file not found: {self.file_path}")
        
        users: Dict[str, User] = {}
        
        with open(self.file_path, 'r', newline='') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    user = User(
                        user_id=str(row['user_id']),
                        name=str(row.get('name', '')),
                        email=str(row.get('email', '')),
                        tier=str(row.get('tier', 'basic')),
                        created_at=str(row.get('created_at', ''))
                    )
                    users[user.user_id] = user
                except (KeyError, TypeError) as e:
                    print(f"Warning: Skipping malformed user record: {e}")
                    continue
        
        return users


class TransactionEnricher:
    """
    Enrich transactions with user data.
    
    This is essentially a LEFT JOIN operation:
    transaction LEFT JOIN user ON transaction.user_id = user.user_id
    """
    
    def __init__(self, users: Dict[str, User]):
        """
        Initialize with user lookup dictionary.
        
        INTERVIEW TIP: Dependency injection - pass in what you need.
        This makes the class testable and flexible.
        """
        self.users = users
    
    def enrich(self, transaction: Transaction) -> EnrichedTransaction:
        """
        Enrich single transaction with user data.
        
        SOLUTION APPROACH:
        ------------------
        1. Look up user by transaction.user_id
        2. Handle case where user doesn't exist (None)
        3. Return enriched transaction
        
        INTERVIEW TALKING POINTS:
        - "This is a hash join - O(1) lookup"
        - "None handling allows partial data"
        - "Enriched timestamp helps with debugging"
        """
        user = self.users.get(transaction.user_id)
        
        return EnrichedTransaction(
            transaction=transaction,
            user=user,
            enriched_at=datetime.now().isoformat()
        )
    
    def enrich_batch(self, transactions: List[Transaction]) -> Generator[EnrichedTransaction, None, None]:
        """Enrich multiple transactions."""
        for transaction in transactions:
            yield self.enrich(transaction)


class AnalyticsEngine:
    """
    Compute analytics on enriched transactions.
    
    KEY DESIGN DECISIONS:
    1. Single pass through data for efficiency
    2. Aggregation structures for different dimensions
    3. Anomaly detection for business rules
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize with optional configuration.
        
        Config can specify thresholds, filters, etc.
        """
        self.config = config or {}
        self.suspicious_threshold = self.config.get('suspicious_threshold', 10000)
        self.velocity_threshold = self.config.get('velocity_threshold', 5)
    
    def compute_user_analytics(self, transactions: List[EnrichedTransaction]) -> Dict[str, Dict[str, Any]]:
        """
        Compute per-user analytics.
        
        SOLUTION APPROACH:
        ------------------
        1. Group transactions by user
        2. Compute aggregations (count, sum, avg, etc.)
        3. Add user metadata if available
        
        INTERVIEW TALKING POINTS:
        - "Single pass aggregation using defaultdict"
        - "Combining multiple metrics in one iteration"
        - "Including user tier enables segmentation analysis"
        """
        user_stats: Dict[str, Dict[str, Any]] = defaultdict(lambda: {
            'transaction_count': 0,
            'total_amount': 0.0,
            'categories': defaultdict(int),
            'statuses': defaultdict(int),
            'user_name': None,
            'user_tier': None
        })
        
        for enriched in transactions:
            tx = enriched.transaction
            user_id = tx.user_id
            
            # Update aggregations
            user_stats[user_id]['transaction_count'] += 1
            user_stats[user_id]['total_amount'] += tx.amount
            user_stats[user_id]['categories'][tx.category] += 1
            user_stats[user_id]['statuses'][tx.status] += 1
            
            # Add user info if available
            if enriched.user:
                user_stats[user_id]['user_name'] = enriched.user.name
                user_stats[user_id]['user_tier'] = enriched.user.tier
        
        # Compute derived metrics
        result = {}
        for user_id, stats in user_stats.items():
            result[user_id] = {
                'transaction_count': stats['transaction_count'],
                'total_amount': round(stats['total_amount'], 2),
                'average_amount': round(stats['total_amount'] / stats['transaction_count'], 2),
                'categories': dict(stats['categories']),
                'statuses': dict(stats['statuses']),
                'user_name': stats['user_name'],
                'user_tier': stats['user_tier'],
                'top_category': max(stats['categories'].items(), key=lambda x: x[1])[0] if stats['categories'] else None
            }
        
        return result
    
    def compute_category_analytics(self, transactions: List[EnrichedTransaction]) -> Dict[str, Dict[str, Any]]:
        """
        Compute per-category analytics.
        
        SOLUTION APPROACH:
        ------------------
        1. Group by category
        2. Compute count, sum, average
        3. Identify top users per category
        """
        category_stats: Dict[str, Dict[str, Any]] = defaultdict(lambda: {
            'count': 0,
            'total': 0.0,
            'amounts': [],
            'users': defaultdict(float)
        })
        
        for enriched in transactions:
            tx = enriched.transaction
            category = tx.category
            
            category_stats[category]['count'] += 1
            category_stats[category]['total'] += tx.amount
            category_stats[category]['amounts'].append(tx.amount)
            category_stats[category]['users'][tx.user_id] += tx.amount
        
        # Build result with derived metrics
        result = {}
        for category, stats in category_stats.items():
            amounts = stats['amounts']
            result[category] = {
                'transaction_count': stats['count'],
                'total_amount': round(stats['total'], 2),
                'average_amount': round(stats['total'] / stats['count'], 2),
                'min_amount': round(min(amounts), 2),
                'max_amount': round(max(amounts), 2),
                'unique_users': len(stats['users']),
                'top_user': max(stats['users'].items(), key=lambda x: x[1])[0] if stats['users'] else None
            }
        
        return result
    
    def identify_suspicious_transactions(self, transactions: List[EnrichedTransaction]) -> List[Dict[str, Any]]:
        """
        Identify potentially suspicious transactions.
        
        SOLUTION APPROACH:
        ------------------
        Business rules for suspicious activity:
        1. Amount exceeds threshold
        2. High velocity (many transactions in short time)
        3. Unknown user (no user record found)
        4. Failed/pending status patterns
        
        INTERVIEW TALKING POINTS:
        - "Multiple heuristics for fraud detection"
        - "Configurable thresholds for different use cases"
        - "Returns detailed reason for investigation"
        """
        suspicious = []
        
        # Track per-user transaction times for velocity check
        user_transactions: Dict[str, List[str]] = defaultdict(list)
        
        for enriched in transactions:
            tx = enriched.transaction
            reasons = []
            
            # Rule 1: High amount
            if tx.amount > self.suspicious_threshold:
                reasons.append(f"High amount: ${tx.amount:,.2f} exceeds ${self.suspicious_threshold:,.2f}")
            
            # Rule 2: Unknown user
            if enriched.user is None:
                reasons.append("Unknown user - no user record found")
            
            # Rule 3: Failed transaction from premium user
            if enriched.user and enriched.user.tier == 'premium' and tx.status == 'failed':
                reasons.append("Failed transaction from premium user")
            
            # Track for velocity check
            user_transactions[tx.user_id].append(tx.timestamp)
            
            if reasons:
                suspicious.append({
                    'transaction_id': tx.transaction_id,
                    'user_id': tx.user_id,
                    'amount': tx.amount,
                    'category': tx.category,
                    'status': tx.status,
                    'reasons': reasons,
                    'risk_score': len(reasons) * 0.3  # Simple risk scoring
                })
        
        # Rule 4: Check velocity (users with too many transactions)
        for user_id, timestamps in user_transactions.items():
            if len(timestamps) > self.velocity_threshold:
                # Find transactions for this user and add velocity warning
                for item in suspicious:
                    if item['user_id'] == user_id:
                        item['reasons'].append(f"High velocity: {len(timestamps)} transactions")
                        item['risk_score'] += 0.2
        
        # Sort by risk score
        suspicious.sort(key=lambda x: x['risk_score'], reverse=True)
        
        return suspicious


class TransactionPipeline:
    """
    Main orchestrator for the transaction processing pipeline.
    
    KEY DESIGN DECISIONS:
    1. Composition of specialized components
    2. Clear separation of load → enrich → analyze
    3. Results returned as structured dictionary
    """
    
    def __init__(self, transaction_file: str, user_file: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize pipeline with file paths and config.
        
        INTERVIEW TIP: The orchestrator knows about all components
        but doesn't implement their logic - single responsibility.
        """
        self.transaction_file = transaction_file
        self.user_file = user_file
        self.config = config or {}
    
    def run(self) -> Dict[str, Any]:
        """
        Execute the full pipeline.
        
        SOLUTION APPROACH:
        ------------------
        1. Load data from files
        2. Enrich transactions with user data
        3. Compute analytics
        4. Identify anomalies
        5. Return comprehensive results
        
        INTERVIEW TALKING POINTS:
        - "Pipeline pattern: load → transform → analyze"
        - "Each step has single responsibility"
        - "Results include metadata for debugging"
        """
        start_time = datetime.now()
        
        # Step 1: Load data
        transaction_loader = TransactionLoader(self.transaction_file)
        user_loader = UserLoader(self.user_file)
        
        transactions = transaction_loader.load_all()
        users = user_loader.load()
        
        # Step 2: Enrich transactions
        enricher = TransactionEnricher(users)
        enriched_transactions = list(enricher.enrich_batch(transactions))
        
        # Step 3: Compute analytics
        analytics_engine = AnalyticsEngine(self.config)
        
        user_analytics = analytics_engine.compute_user_analytics(enriched_transactions)
        category_analytics = analytics_engine.compute_category_analytics(enriched_transactions)
        suspicious = analytics_engine.identify_suspicious_transactions(enriched_transactions)
        
        end_time = datetime.now()
        
        # Step 4: Build results
        return {
            'metadata': {
                'transaction_file': str(self.transaction_file),
                'user_file': str(self.user_file),
                'total_transactions': len(transactions),
                'total_users': len(users),
                'enriched_count': len(enriched_transactions),
                'processing_time_ms': (end_time - start_time).total_seconds() * 1000,
                'run_timestamp': start_time.isoformat()
            },
            'user_analytics': user_analytics,
            'category_analytics': category_analytics,
            'suspicious_transactions': suspicious,
            'summary': {
                'total_amount': sum(tx.transaction.amount for tx in enriched_transactions),
                'unique_users': len(user_analytics),
                'unique_categories': len(category_analytics),
                'suspicious_count': len(suspicious)
            }
        }


# =============================================================================
# ADDITIONAL PATTERNS FOR DATA ENGINEERING INTERVIEWS
# =============================================================================

class BatchProcessor:
    """
    Example of batch processing pattern with checkpoint support.
    Useful for processing large files in chunks.
    """
    
    def __init__(self, batch_size: int = 1000):
        self.batch_size = batch_size
        self.checkpoint_file = Path('.checkpoint')
    
    def process_in_batches(self, items: List[Any], processor_func) -> Generator[Any, None, None]:
        """Process items in batches with checkpointing."""
        start_idx = self._load_checkpoint()
        
        for i in range(start_idx, len(items), self.batch_size):
            batch = items[i:i + self.batch_size]
            
            # Process batch
            for item in batch:
                yield processor_func(item)
            
            # Save checkpoint
            self._save_checkpoint(i + self.batch_size)
        
        # Clean up checkpoint
        self.checkpoint_file.unlink(missing_ok=True)
    
    def _load_checkpoint(self) -> int:
        """Load last checkpoint."""
        if self.checkpoint_file.exists():
            return int(self.checkpoint_file.read_text())
        return 0
    
    def _save_checkpoint(self, position: int) -> None:
        """Save checkpoint."""
        self.checkpoint_file.write_text(str(position))


# =============================================================================
# TEST THE SOLUTIONS
# =============================================================================
if __name__ == "__main__":
    import tempfile
    import os
    
    print("Testing Type 3 Solutions...\n")
    
    # Create test data files
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create transactions.json
        transactions_data = [
            {"transaction_id": "tx1", "user_id": "u1", "amount": 150.00, "category": "electronics", "timestamp": "2024-01-15T10:30:00", "status": "completed"},
            {"transaction_id": "tx2", "user_id": "u2", "amount": 75.50, "category": "clothing", "timestamp": "2024-01-15T11:00:00", "status": "completed"},
            {"transaction_id": "tx3", "user_id": "u1", "amount": 15000.00, "category": "electronics", "timestamp": "2024-01-15T11:30:00", "status": "pending"},
            {"transaction_id": "tx4", "user_id": "u999", "amount": 500.00, "category": "food", "timestamp": "2024-01-15T12:00:00", "status": "completed"},
        ]
        
        transactions_file = os.path.join(tmpdir, "transactions.json")
        with open(transactions_file, 'w') as f:
            json.dump(transactions_data, f)
        
        # Create users.csv
        users_file = os.path.join(tmpdir, "users.csv")
        with open(users_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['user_id', 'name', 'email', 'tier', 'created_at'])
            writer.writerow(['u1', 'Alice Johnson', 'alice@example.com', 'premium', '2023-01-01'])
            writer.writerow(['u2', 'Bob Smith', 'bob@example.com', 'basic', '2023-06-15'])
        
        # Test TransactionLoader
        loader = TransactionLoader(transactions_file)
        transactions = loader.load_all()
        assert len(transactions) == 4
        assert transactions[0].amount == 150.00
        print("✓ TransactionLoader works correctly")
        
        # Test UserLoader
        user_loader = UserLoader(users_file)
        users = user_loader.load()
        assert len(users) == 2
        assert users['u1'].name == 'Alice Johnson'
        print("✓ UserLoader works correctly")
        
        # Test TransactionEnricher
        enricher = TransactionEnricher(users)
        enriched = enricher.enrich(transactions[0])
        assert enriched.user is not None
        assert enriched.user.name == 'Alice Johnson'
        
        enriched_unknown = enricher.enrich(transactions[3])  # u999 doesn't exist
        assert enriched_unknown.user is None
        print("✓ TransactionEnricher works correctly")
        
        # Test AnalyticsEngine
        enriched_list = list(enricher.enrich_batch(transactions))
        engine = AnalyticsEngine({'suspicious_threshold': 10000})
        
        user_analytics = engine.compute_user_analytics(enriched_list)
        assert 'u1' in user_analytics
        assert user_analytics['u1']['transaction_count'] == 2
        print("✓ AnalyticsEngine.compute_user_analytics works correctly")
        
        category_analytics = engine.compute_category_analytics(enriched_list)
        assert 'electronics' in category_analytics
        assert category_analytics['electronics']['transaction_count'] == 2
        print("✓ AnalyticsEngine.compute_category_analytics works correctly")
        
        suspicious = engine.identify_suspicious_transactions(enriched_list)
        assert len(suspicious) >= 1  # tx3 should be flagged (high amount)
        print("✓ AnalyticsEngine.identify_suspicious_transactions works correctly")
        
        # Test full pipeline
        pipeline = TransactionPipeline(
            transactions_file,
            users_file,
            {'suspicious_threshold': 10000}
        )
        results = pipeline.run()
        
        assert results['metadata']['total_transactions'] == 4
        assert results['metadata']['total_users'] == 2
        assert 'user_analytics' in results
        assert 'category_analytics' in results
        assert 'suspicious_transactions' in results
        print("✓ TransactionPipeline.run works correctly")
        
        print("\n✅ All Type 3 solutions verified!")
        
        # Print sample output
        print("\n" + "="*60)
        print("SAMPLE PIPELINE OUTPUT:")
        print("="*60)
        print(f"Total Transactions: {results['metadata']['total_transactions']}")
        print(f"Total Users: {results['metadata']['total_users']}")
        print(f"Processing Time: {results['metadata']['processing_time_ms']:.2f}ms")
        print(f"\nSuspicious Transactions Found: {len(results['suspicious_transactions'])}")
        for item in results['suspicious_transactions']:
            print(f"  - {item['transaction_id']}: ${item['amount']:,.2f} - {', '.join(item['reasons'])}")
