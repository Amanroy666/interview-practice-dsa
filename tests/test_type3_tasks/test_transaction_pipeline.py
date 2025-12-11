"""
Test suite for Type 3 - Transaction Pipeline

Run with: pytest tests/test_type3_tasks/test_transaction_pipeline.py -v
"""

import pytest
import json
import tempfile
from pathlib import Path
from datetime import datetime
from problems.type3_tasks.transaction_pipeline import (
    Transaction,
    User,
    TransactionLoader,
    UserLoader,
    TransactionEnricher,
    AnalyticsEngine,
    TransactionPipeline,
    UserAnalytics,
    SuspiciousTransaction,
)


@pytest.fixture
def sample_transactions_json():
    """Create temporary transactions JSON file."""
    data = {
        "transactions": [
            {
                "id": "TXN001", "user_id": "U001", "amount": 150.50,
                "category": "FOOD", "timestamp": "2024-01-15T10:30:00Z",
                "status": "completed"
            },
            {
                "id": "TXN002", "user_id": "U002", "amount": 2500.00,
                "category": "ELECTRONICS", "timestamp": "2024-01-15T11:45:00Z",
                "status": "completed"
            },
            {
                "id": "TXN003", "user_id": "U001", "amount": 75.25,
                "category": "FOOD", "timestamp": "2024-01-15T12:00:00Z",
                "status": "pending"
            },
        ],
        "metadata": {"source": "test"}
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(data, f)
        return f.name


@pytest.fixture
def sample_users_csv():
    """Create temporary users CSV file."""
    content = """user_id,name,email,registration_date,tier,country
U001,John Smith,john@email.com,2023-01-15,gold,USA
U002,Jane Doe,jane@email.com,2023-03-20,platinum,UK
"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(content)
        return f.name


@pytest.fixture
def sample_config_json():
    """Create temporary config JSON file."""
    config = {
        "thresholds": {
            "high_value_transaction": 1000,
            "suspicious_amount": 5000
        }
    }
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(config, f)
        return f.name


@pytest.fixture
def sample_users():
    """Create sample user dictionary."""
    return {
        "U001": User(
            user_id="U001", name="John Smith", email="john@email.com",
            registration_date=datetime(2023, 1, 15), tier="gold", country="USA"
        ),
        "U002": User(
            user_id="U002", name="Jane Doe", email="jane@email.com",
            registration_date=datetime(2023, 3, 20), tier="platinum", country="UK"
        ),
    }


@pytest.fixture
def sample_transactions():
    """Create sample transaction list."""
    return [
        Transaction(
            id="TXN001", user_id="U001", amount=150.50, category="FOOD",
            timestamp=datetime(2024, 1, 15, 10, 30), status="completed"
        ),
        Transaction(
            id="TXN002", user_id="U002", amount=2500.00, category="ELECTRONICS",
            timestamp=datetime(2024, 1, 15, 11, 45), status="completed"
        ),
        Transaction(
            id="TXN003", user_id="U001", amount=75.25, category="FOOD",
            timestamp=datetime(2024, 1, 15, 12, 0), status="pending"
        ),
    ]


class TestTransactionLoader:
    """Tests for TransactionLoader."""
    
    def test_load_returns_generator(self, sample_transactions_json):
        """Test that load returns a generator."""
        loader = TransactionLoader(sample_transactions_json)
        result = loader.load_transactions()
        # Should be a generator
        assert hasattr(result, '__iter__')
        assert hasattr(result, '__next__')
    
    def test_load_transaction_count(self, sample_transactions_json):
        """Test correct number of transactions loaded."""
        loader = TransactionLoader(sample_transactions_json)
        transactions = list(loader.load_transactions())
        assert len(transactions) == 3
    
    def test_transaction_fields(self, sample_transactions_json):
        """Test transaction fields are parsed correctly."""
        loader = TransactionLoader(sample_transactions_json)
        transactions = list(loader.load_transactions())
        first = transactions[0]
        
        assert first.id == "TXN001"
        assert first.user_id == "U001"
        assert first.amount == 150.50
        assert first.category == "FOOD"
        assert isinstance(first.timestamp, datetime)
        assert first.status == "completed"
    
    def test_file_not_found(self):
        """Test FileNotFoundError for missing file."""
        loader = TransactionLoader("nonexistent.json")
        with pytest.raises(FileNotFoundError):
            list(loader.load_transactions())


class TestUserLoader:
    """Tests for UserLoader."""
    
    def test_load_users(self, sample_users_csv):
        """Test users are loaded as dictionary."""
        loader = UserLoader(sample_users_csv)
        users = loader.load_users()
        
        assert isinstance(users, dict)
        assert len(users) == 2
        assert "U001" in users
        assert "U002" in users
    
    def test_user_fields(self, sample_users_csv):
        """Test user fields are parsed correctly."""
        loader = UserLoader(sample_users_csv)
        users = loader.load_users()
        
        user = users["U001"]
        assert user.name == "John Smith"
        assert user.tier == "gold"
        assert user.country == "USA"
    
    def test_file_not_found(self):
        """Test FileNotFoundError for missing file."""
        loader = UserLoader("nonexistent.csv")
        with pytest.raises(FileNotFoundError):
            loader.load_users()


class TestTransactionEnricher:
    """Tests for TransactionEnricher."""
    
    def test_enrich_with_user_data(self, sample_users):
        """Test transaction is enriched with user data."""
        enricher = TransactionEnricher(sample_users)
        transaction = Transaction(
            id="TXN001", user_id="U001", amount=100.0, category="FOOD",
            timestamp=datetime.now(), status="completed"
        )
        
        enriched = enricher.enrich(transaction)
        
        assert enriched.user_name == "John Smith"
        assert enriched.user_tier == "gold"
        assert enriched.user_country == "USA"
    
    def test_enrich_unknown_user(self, sample_users):
        """Test enrichment with unknown user."""
        enricher = TransactionEnricher(sample_users)
        transaction = Transaction(
            id="TXN001", user_id="U999", amount=100.0, category="FOOD",
            timestamp=datetime.now(), status="completed"
        )
        
        enriched = enricher.enrich(transaction)
        
        assert enriched.user_name is None
        assert enriched.user_tier is None
    
    def test_original_not_modified(self, sample_users):
        """Test that original transaction is not modified."""
        enricher = TransactionEnricher(sample_users)
        original = Transaction(
            id="TXN001", user_id="U001", amount=100.0, category="FOOD",
            timestamp=datetime.now(), status="completed"
        )
        
        enricher.enrich(original)
        
        assert original.user_name is None


class TestAnalyticsEngine:
    """Tests for AnalyticsEngine."""
    
    @pytest.fixture
    def engine(self):
        """Create analytics engine with test config."""
        config = {
            "thresholds": {
                "high_value_transaction": 1000,
                "suspicious_amount": 5000
            }
        }
        return AnalyticsEngine(config)
    
    @pytest.fixture
    def enriched_transactions(self, sample_transactions, sample_users):
        """Create enriched transactions."""
        enricher = TransactionEnricher(sample_users)
        return [enricher.enrich(t) for t in sample_transactions]
    
    def test_user_analytics_count(self, engine, enriched_transactions):
        """Test user transaction count."""
        analytics = engine.compute_user_analytics(enriched_transactions)
        
        assert analytics["U001"].total_transactions == 2
        assert analytics["U002"].total_transactions == 1
    
    def test_user_analytics_completed_count(self, engine, enriched_transactions):
        """Test completed transaction count."""
        analytics = engine.compute_user_analytics(enriched_transactions)
        
        # U001 has 1 completed, 1 pending
        assert analytics["U001"].completed_transactions == 1
        # U002 has 1 completed
        assert analytics["U002"].completed_transactions == 1
    
    def test_user_analytics_total_amount(self, engine, enriched_transactions):
        """Test total amount calculation."""
        analytics = engine.compute_user_analytics(enriched_transactions)
        
        # U001: Only completed = 150.50
        assert analytics["U001"].total_amount == 150.50
        # U002: 2500.00
        assert analytics["U002"].total_amount == 2500.00
    
    def test_category_analytics(self, engine, sample_transactions):
        """Test category analytics."""
        analytics = engine.compute_category_analytics(sample_transactions)
        
        # Only completed transactions
        assert "FOOD" in analytics
        assert analytics["FOOD"]["count"] == 1  # Only completed FOOD
        assert analytics["ELECTRONICS"]["count"] == 1
    
    def test_identify_suspicious_high_amount(self, engine):
        """Test suspicious transaction detection - high amount."""
        transactions = [
            Transaction(
                id="TXN001", user_id="U001", amount=6000.0, category="FOOD",
                timestamp=datetime.now(), status="completed"
            )
        ]
        
        suspicious = engine.identify_suspicious(transactions)
        
        assert len(suspicious) == 1
        assert any("exceed" in r.lower() or "threshold" in r.lower() 
                   for r in suspicious[0].reasons)
    
    def test_identify_suspicious_failed(self, engine):
        """Test suspicious transaction detection - failed status."""
        transactions = [
            Transaction(
                id="TXN001", user_id="U001", amount=100.0, category="FOOD",
                timestamp=datetime.now(), status="failed"
            )
        ]
        
        suspicious = engine.identify_suspicious(transactions)
        
        assert len(suspicious) == 1
        assert any("failed" in r.lower() for r in suspicious[0].reasons)
    
    def test_identify_suspicious_negative_non_refund(self, engine):
        """Test suspicious transaction detection - negative non-refund."""
        transactions = [
            Transaction(
                id="TXN001", user_id="U001", amount=-100.0, category="FOOD",
                timestamp=datetime.now(), status="completed"
            )
        ]
        
        suspicious = engine.identify_suspicious(transactions)
        
        assert len(suspicious) == 1
        assert any("negative" in r.lower() for r in suspicious[0].reasons)


class TestTransactionPipeline:
    """Tests for complete pipeline."""
    
    def test_pipeline_runs(
        self, sample_transactions_json, sample_users_csv, sample_config_json
    ):
        """Test that pipeline executes without error."""
        pipeline = TransactionPipeline(
            transactions_path=sample_transactions_json,
            users_path=sample_users_csv,
            config_path=sample_config_json
        )
        
        report = pipeline.run()
        
        assert report is not None
        assert 'summary' in report
        assert 'user_analytics' in report
        assert 'category_analytics' in report
    
    def test_pipeline_summary(
        self, sample_transactions_json, sample_users_csv, sample_config_json
    ):
        """Test pipeline summary statistics."""
        pipeline = TransactionPipeline(
            transactions_path=sample_transactions_json,
            users_path=sample_users_csv,
            config_path=sample_config_json
        )
        
        report = pipeline.run()
        summary = report['summary']
        
        assert summary['total_transactions'] == 3
        assert summary['total_users'] == 2  # U001 and U002
    
    def test_pipeline_config_loading(
        self, sample_transactions_json, sample_users_csv, sample_config_json
    ):
        """Test that config is loaded correctly."""
        pipeline = TransactionPipeline(
            transactions_path=sample_transactions_json,
            users_path=sample_users_csv,
            config_path=sample_config_json
        )
        
        config = pipeline.load_config()
        
        assert 'thresholds' in config
        assert config['thresholds']['suspicious_amount'] == 5000
