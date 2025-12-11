"""
TYPE 3: End-to-End Task - Transaction Analytics Pipeline
=========================================================

PROBLEM STATEMENT:
------------------
You are given transaction data (data/transactions.json) and user data (data/users.csv).
Build a complete data pipeline that:

1. Loads and validates the transaction data
2. Enriches transactions with user information
3. Computes analytics per user and category
4. Identifies suspicious transactions
5. Generates a summary report

TIME LIMIT: 20-25 minutes (typical interview)

REQUIREMENTS:
-------------
1. Use OOP principles - create classes for different responsibilities
2. Handle errors gracefully (file not found, invalid data, etc.)
3. Use generators for memory efficiency where applicable
4. Write clean, well-documented code
5. All tests in test_type3_tasks/test_transaction_pipeline.py must pass

RUN TESTS: pytest tests/test_type3_tasks/test_transaction_pipeline.py -v
"""

import json
import csv
from typing import Dict, List, Optional, Any, Generator
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from collections import defaultdict


@dataclass
class Transaction:
    """Represents a single transaction."""
    id: str
    user_id: str
    amount: float
    category: str
    timestamp: datetime
    status: str
    # Enriched fields (populated after joining with user data)
    user_name: Optional[str] = None
    user_tier: Optional[str] = None
    user_country: Optional[str] = None


@dataclass
class User:
    """Represents a user."""
    user_id: str
    name: str
    email: str
    registration_date: datetime
    tier: str
    country: str


@dataclass
class UserAnalytics:
    """Analytics for a single user."""
    user_id: str
    user_name: str
    total_transactions: int = 0
    completed_transactions: int = 0
    total_amount: float = 0.0
    average_amount: float = 0.0
    category_breakdown: Dict[str, float] = field(default_factory=dict)


@dataclass
class SuspiciousTransaction:
    """Represents a flagged suspicious transaction."""
    transaction: Transaction
    reasons: List[str]


class TransactionLoader:
    """
    Responsible for loading and parsing transaction data.
    
    TODO: Implement all methods marked with # YOUR CODE HERE
    """
    
    def __init__(self, filepath: str):
        """
        Initialize with path to transactions JSON file.
        
        Args:
            filepath: Path to transactions.json
        """
        self.filepath = Path(filepath)
    
    def load_transactions(self) -> Generator[Transaction, None, None]:
        """
        Load transactions from JSON file.
        
        Yields:
            Transaction objects one at a time (memory efficient)
            
        Raises:
            FileNotFoundError: If file doesn't exist
            json.JSONDecodeError: If JSON is invalid
            
        Note:
            - Parse timestamp strings to datetime objects
            - Skip invalid transactions (missing required fields)
            - Use generator to avoid loading all into memory
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass


class UserLoader:
    """
    Responsible for loading and parsing user data.
    """
    
    def __init__(self, filepath: str):
        """
        Initialize with path to users CSV file.
        
        Args:
            filepath: Path to users.csv
        """
        self.filepath = Path(filepath)
    
    def load_users(self) -> Dict[str, User]:
        """
        Load users from CSV file into a dictionary.
        
        Returns:
            Dictionary mapping user_id to User object
            
        Raises:
            FileNotFoundError: If file doesn't exist
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass


class TransactionEnricher:
    """
    Enriches transactions with user data.
    """
    
    def __init__(self, users: Dict[str, User]):
        """
        Initialize with user lookup dictionary.
        
        Args:
            users: Dictionary mapping user_id to User
        """
        self.users = users
    
    def enrich(self, transaction: Transaction) -> Transaction:
        """
        Enrich a transaction with user data.
        
        Args:
            transaction: Transaction to enrich
            
        Returns:
            New Transaction with user fields populated
            (returns copy, don't modify original)
            
        Note:
            If user not found, leave enriched fields as None
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass


class AnalyticsEngine:
    """
    Computes analytics from transactions.
    """
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize with configuration.
        
        Args:
            config: Configuration dictionary with thresholds
        """
        self.config = config
        self.high_value_threshold = config.get('thresholds', {}).get(
            'high_value_transaction', 1000
        )
        self.suspicious_threshold = config.get('thresholds', {}).get(
            'suspicious_amount', 5000
        )
    
    def compute_user_analytics(
        self, 
        transactions: List[Transaction]
    ) -> Dict[str, UserAnalytics]:
        """
        Compute analytics per user.
        
        Args:
            transactions: List of enriched transactions
            
        Returns:
            Dictionary mapping user_id to UserAnalytics
            
        Compute for each user:
        - total_transactions: Count of all transactions
        - completed_transactions: Count where status='completed'
        - total_amount: Sum of amounts (completed only)
        - average_amount: Average of amounts (completed only)
        - category_breakdown: Dict of category -> total amount
        
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass
    
    def compute_category_analytics(
        self, 
        transactions: List[Transaction]
    ) -> Dict[str, Dict[str, Any]]:
        """
        Compute analytics per category.
        
        Args:
            transactions: List of transactions
            
        Returns:
            Dictionary mapping category to analytics:
            {
                'FOOD': {
                    'count': 10,
                    'total_amount': 500.0,
                    'average_amount': 50.0
                },
                ...
            }
            
        Note: Only include completed transactions
        
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass
    
    def identify_suspicious(
        self, 
        transactions: List[Transaction]
    ) -> List[SuspiciousTransaction]:
        """
        Identify suspicious transactions.
        
        A transaction is suspicious if ANY of:
        1. Amount exceeds suspicious_threshold (from config)
        2. Amount is negative (not a refund category)
        3. Status is 'failed'
        
        Args:
            transactions: List of transactions
            
        Returns:
            List of SuspiciousTransaction with reasons
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass


class TransactionPipeline:
    """
    Main pipeline orchestrator.
    
    Coordinates loading, enriching, and analyzing transactions.
    """
    
    def __init__(
        self, 
        transactions_path: str,
        users_path: str,
        config_path: str
    ):
        """
        Initialize the pipeline with data paths.
        
        Args:
            transactions_path: Path to transactions.json
            users_path: Path to users.csv
            config_path: Path to config.json
        """
        self.transactions_path = transactions_path
        self.users_path = users_path
        self.config_path = config_path
        self._config: Optional[Dict] = None
        self._transactions: List[Transaction] = []
        self._users: Dict[str, User] = {}
    
    def load_config(self) -> Dict[str, Any]:
        """
        Load configuration from JSON file.
        
        Returns:
            Configuration dictionary
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass
    
    def run(self) -> Dict[str, Any]:
        """
        Execute the full pipeline.
        
        Steps:
        1. Load config
        2. Load users
        3. Load and enrich transactions
        4. Compute user analytics
        5. Compute category analytics
        6. Identify suspicious transactions
        7. Return complete report
        
        Returns:
            Report dictionary with structure:
            {
                'summary': {
                    'total_transactions': int,
                    'total_users': int,
                    'total_amount': float,
                    'date_range': {'start': str, 'end': str}
                },
                'user_analytics': {...},
                'category_analytics': {...},
                'suspicious_transactions': [...]
            }
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass


# ============================================================
# HELPER FUNCTIONS (you can use these)
# ============================================================

def parse_timestamp(timestamp_str: str) -> datetime:
    """Parse ISO format timestamp string to datetime."""
    return datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))


def format_currency(amount: float) -> str:
    """Format amount as currency string."""
    return f"${amount:,.2f}"


# ============================================================
# MAIN - For testing your implementation
# ============================================================

if __name__ == "__main__":
    # Test your implementation
    import os
    
    # Get the data directory path
    current_dir = Path(__file__).parent.parent.parent
    data_dir = current_dir / "data"
    
    print(f"Looking for data in: {data_dir}")
    
    try:
        pipeline = TransactionPipeline(
            transactions_path=str(data_dir / "transactions.json"),
            users_path=str(data_dir / "users.csv"),
            config_path=str(data_dir / "config.json")
        )
        
        report = pipeline.run()
        
        print("\n" + "="*60)
        print("PIPELINE EXECUTION COMPLETE")
        print("="*60)
        
        if report:
            print(f"\nSummary:")
            summary = report.get('summary', {})
            print(f"  Total Transactions: {summary.get('total_transactions', 'N/A')}")
            print(f"  Total Users: {summary.get('total_users', 'N/A')}")
            print(f"  Total Amount: {format_currency(summary.get('total_amount', 0))}")
            
            suspicious = report.get('suspicious_transactions', [])
            print(f"\n  Suspicious Transactions: {len(suspicious)}")
            for sus in suspicious[:3]:  # Show first 3
                print(f"    - {sus.transaction.id}: {sus.reasons}")
        else:
            print("Pipeline returned None - implement the methods!")
            
    except Exception as e:
        print(f"Error running pipeline: {e}")
        import traceback
        traceback.print_exc()
