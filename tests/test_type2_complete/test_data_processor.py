"""
Test suite for Type 2 - Data Processor

Run with: pytest tests/test_type2_complete/test_data_processor.py -v
"""

import pytest
from datetime import datetime
from problems.type2_complete.data_processor import (
    DataProcessor,
    Record,
    RecordBuilder,
)


@pytest.fixture
def sample_config():
    """Sample configuration for testing."""
    return {
        'min_value': 0,
        'max_value': 10000,
        'allowed_categories': ['A', 'B', 'C']
    }


@pytest.fixture
def processor(sample_config):
    """Create a DataProcessor with sample config."""
    return DataProcessor(sample_config)


@pytest.fixture
def valid_record():
    """Create a valid test record."""
    return Record(
        id=1,
        name="Test Record",
        value=500.0,
        timestamp=datetime.now(),
        category="A",
        metadata={}
    )


@pytest.fixture
def sample_records():
    """Create a list of sample records for testing."""
    now = datetime.now()
    return [
        Record(id=1, name="Record A1", value=100.0, timestamp=now, 
               category="A", metadata={}),
        Record(id=2, name="Record A2", value=200.0, timestamp=now, 
               category="A", metadata={}),
        Record(id=3, name="Record B1", value=300.0, timestamp=now, 
               category="B", metadata={}),
        Record(id=4, name="Record B2", value=400.0, timestamp=now, 
               category="B", metadata={}),
        Record(id=5, name="Record C1", value=500.0, timestamp=now, 
               category="C", metadata={}),
    ]


class TestValidateRecord:
    """Tests for validate_record method."""
    
    def test_valid_record(self, processor, valid_record):
        """Test that valid record passes validation."""
        assert processor.validate_record(valid_record) is True
    
    def test_value_below_minimum(self, processor):
        """Test record with value below minimum."""
        record = Record(
            id=1, name="Test", value=-10.0, 
            timestamp=datetime.now(), category="A", metadata={}
        )
        assert processor.validate_record(record) is False
    
    def test_value_above_maximum(self, processor):
        """Test record with value above maximum."""
        record = Record(
            id=1, name="Test", value=20000.0,
            timestamp=datetime.now(), category="A", metadata={}
        )
        assert processor.validate_record(record) is False
    
    def test_invalid_category(self, processor):
        """Test record with invalid category."""
        record = Record(
            id=1, name="Test", value=100.0,
            timestamp=datetime.now(), category="X", metadata={}
        )
        assert processor.validate_record(record) is False
    
    def test_empty_name(self, processor):
        """Test record with empty name."""
        record = Record(
            id=1, name="", value=100.0,
            timestamp=datetime.now(), category="A", metadata={}
        )
        assert processor.validate_record(record) is False
    
    def test_negative_id(self, processor):
        """Test record with negative ID."""
        record = Record(
            id=-1, name="Test", value=100.0,
            timestamp=datetime.now(), category="A", metadata={}
        )
        assert processor.validate_record(record) is False
    
    def test_boundary_values(self, processor):
        """Test boundary values (min and max)."""
        record_min = Record(
            id=1, name="Test", value=0.0,
            timestamp=datetime.now(), category="A", metadata={}
        )
        record_max = Record(
            id=1, name="Test", value=10000.0,
            timestamp=datetime.now(), category="A", metadata={}
        )
        assert processor.validate_record(record_min) is True
        assert processor.validate_record(record_max) is True


class TestTransformRecord:
    """Tests for transform_record method."""
    
    def test_name_uppercase(self, processor, valid_record):
        """Test that name is converted to uppercase."""
        transformed = processor.transform_record(valid_record)
        assert transformed.name == valid_record.name.upper()
    
    def test_value_rounded(self, processor):
        """Test that value is rounded to 2 decimal places."""
        record = Record(
            id=1, name="Test", value=123.456789,
            timestamp=datetime.now(), category="A", metadata={}
        )
        transformed = processor.transform_record(record)
        assert transformed.value == 123.46
    
    def test_processed_at_added(self, processor, valid_record):
        """Test that processed_at is added to metadata."""
        transformed = processor.transform_record(valid_record)
        assert 'processed_at' in transformed.metadata
    
    def test_high_value_flag(self, processor):
        """Test that high_value flag is added for values > 10000."""
        record = Record(
            id=1, name="Test", value=15000.0,
            timestamp=datetime.now(), category="A", metadata={}
        )
        # Use processor with higher max_value
        processor = DataProcessor({'max_value': 20000})
        transformed = processor.transform_record(record)
        assert transformed.metadata.get('high_value') is True
    
    def test_original_not_modified(self, processor, valid_record):
        """Test that original record is not modified."""
        original_name = valid_record.name
        processor.transform_record(valid_record)
        assert valid_record.name == original_name


class TestAggregateByCategory:
    """Tests for aggregate_by_category method."""
    
    def test_aggregation_count(self, processor, sample_records):
        """Test count aggregation."""
        result = processor.aggregate_by_category(sample_records)
        assert result['A']['count'] == 2
        assert result['B']['count'] == 2
        assert result['C']['count'] == 1
    
    def test_aggregation_total_value(self, processor, sample_records):
        """Test total value aggregation."""
        result = processor.aggregate_by_category(sample_records)
        assert result['A']['total_value'] == 300.0  # 100 + 200
        assert result['B']['total_value'] == 700.0  # 300 + 400
    
    def test_aggregation_average(self, processor, sample_records):
        """Test average value aggregation."""
        result = processor.aggregate_by_category(sample_records)
        assert result['A']['average_value'] == 150.0
        assert result['B']['average_value'] == 350.0
    
    def test_aggregation_min_max(self, processor, sample_records):
        """Test min/max aggregation."""
        result = processor.aggregate_by_category(sample_records)
        assert result['A']['min_value'] == 100.0
        assert result['A']['max_value'] == 200.0
    
    def test_empty_list(self, processor):
        """Test with empty list."""
        result = processor.aggregate_by_category([])
        assert result == {}


class TestProcessBatch:
    """Tests for process_batch method."""
    
    def test_processes_valid_records(self, processor, sample_records):
        """Test that valid records are processed."""
        results = list(processor.process_batch(sample_records))
        assert len(results) == 5
    
    def test_skips_invalid_records(self, processor):
        """Test that invalid records are skipped."""
        records = [
            Record(id=1, name="Valid", value=100.0,
                   timestamp=datetime.now(), category="A", metadata={}),
            Record(id=2, name="", value=100.0,  # Invalid: empty name
                   timestamp=datetime.now(), category="A", metadata={}),
        ]
        results = list(processor.process_batch(records, skip_invalid=True))
        assert len(results) == 1
    
    def test_raises_on_invalid_when_not_skipping(self, processor):
        """Test that ValueError is raised when skip_invalid=False."""
        records = [
            Record(id=-1, name="Invalid", value=100.0,
                   timestamp=datetime.now(), category="A", metadata={})
        ]
        with pytest.raises(ValueError):
            list(processor.process_batch(records, skip_invalid=False))
    
    def test_updates_cache(self, processor, sample_records):
        """Test that processed records are cached."""
        list(processor.process_batch(sample_records))
        assert processor.get_cached_record(1) is not None
        assert processor.get_cached_record(999) is None
    
    def test_updates_stats(self, processor, sample_records):
        """Test that statistics are updated."""
        list(processor.process_batch(sample_records))
        stats = processor.get_stats()
        assert stats['processed'] == 5
        assert stats['cached'] == 5


class TestRecordBuilder:
    """Tests for RecordBuilder class."""
    
    def test_build_complete_record(self):
        """Test building a complete record."""
        record = (RecordBuilder()
            .with_id(1)
            .with_name("Test Record")
            .with_value(100.0)
            .with_category("A")
            .build())
        
        assert record.id == 1
        assert record.name == "Test Record"
        assert record.value == 100.0
        assert record.category == "A"
    
    def test_missing_id_raises(self):
        """Test that missing ID raises ValueError."""
        with pytest.raises(ValueError):
            (RecordBuilder()
                .with_name("Test")
                .with_value(100.0)
                .with_category("A")
                .build())
    
    def test_missing_name_raises(self):
        """Test that missing name raises ValueError."""
        with pytest.raises(ValueError):
            (RecordBuilder()
                .with_id(1)
                .with_value(100.0)
                .with_category("A")
                .build())
    
    def test_missing_category_raises(self):
        """Test that missing category raises ValueError."""
        with pytest.raises(ValueError):
            (RecordBuilder()
                .with_id(1)
                .with_name("Test")
                .with_value(100.0)
                .build())
    
    def test_with_metadata(self):
        """Test building record with metadata."""
        record = (RecordBuilder()
            .with_id(1)
            .with_name("Test")
            .with_value(100.0)
            .with_category("A")
            .with_metadata("source", "test")
            .with_metadata("version", 1)
            .build())
        
        assert record.metadata['source'] == "test"
        assert record.metadata['version'] == 1
    
    def test_chaining_returns_builder(self):
        """Test that methods return builder for chaining."""
        builder = RecordBuilder()
        assert isinstance(builder.with_id(1), RecordBuilder)
        assert isinstance(builder.with_name("Test"), RecordBuilder)
