"""
TYPE 2: Complete the Code - Data Processing Pipeline
=====================================================

Instructions:
1. Complete the missing methods marked with # TODO
2. Follow the existing code style and patterns
3. Read the docstrings carefully for requirements
4. Run tests: pytest tests/test_type2_complete/test_data_processor.py -v

This simulates a real interview where you need to complete
parts of an existing codebase.
"""

from typing import List, Dict, Any, Optional, Generator
from dataclasses import dataclass
from datetime import datetime
import json


@dataclass
class Record:
    """Represents a single data record."""
    id: int
    name: str
    value: float
    timestamp: datetime
    category: str
    metadata: Dict[str, Any]


class DataProcessor:
    """
    A data processing class that handles validation, transformation,
    and aggregation of records.
    
    This class follows the Builder pattern for configuration and
    processes records through a pipeline.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the data processor.
        
        Args:
            config: Optional configuration dictionary with keys:
                - min_value: Minimum valid value (default: 0)
                - max_value: Maximum valid value (default: 1000000)
                - allowed_categories: List of valid categories
        """
        self.config = config or {}
        self._min_value = self.config.get('min_value', 0)
        self._max_value = self.config.get('max_value', 1000000)
        self._allowed_categories = self.config.get(
            'allowed_categories', 
            ['A', 'B', 'C', 'D']
        )
        self._processed_count = 0
        self._error_count = 0
        self._cache: Dict[int, Record] = {}
    
    @classmethod
    def from_json_config(cls, filepath: str) -> 'DataProcessor':
        """
        Factory method to create DataProcessor from a JSON config file.
        
        Args:
            filepath: Path to JSON configuration file
            
        Returns:
            New DataProcessor instance
            
        Example config.json:
        {
            "min_value": 0,
            "max_value": 500000,
            "allowed_categories": ["A", "B"]
        }
        """
        with open(filepath, 'r') as f:
            config = json.load(f)
        return cls(config)
    
    def validate_record(self, record: Record) -> bool:
        """
        Validate a single record against configured rules.
        
        A record is valid if:
        1. value is between min_value and max_value (inclusive)
        2. category is in allowed_categories
        3. name is not empty
        4. id is positive
        
        Args:
            record: Record to validate
            
        Returns:
            True if valid, False otherwise
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass
    
    def transform_record(self, record: Record) -> Record:
        """
        Transform a record by applying business rules.
        
        Transformations:
        1. Normalize name to uppercase
        2. Round value to 2 decimal places
        3. Add 'processed_at' to metadata with current timestamp
        4. If value > 10000, add 'high_value': True to metadata
        
        Args:
            record: Record to transform
            
        Returns:
            New transformed Record (don't modify original)
            
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass
    
    def aggregate_by_category(
        self, 
        records: List[Record]
    ) -> Dict[str, Dict[str, Any]]:
        """
        Aggregate records by category.
        
        For each category, compute:
        - count: Number of records
        - total_value: Sum of all values
        - average_value: Mean of values (rounded to 2 decimals)
        - min_value: Minimum value
        - max_value: Maximum value
        
        Args:
            records: List of records to aggregate
            
        Returns:
            Dictionary mapping category to aggregation results
            
        Example output:
        {
            'A': {
                'count': 10,
                'total_value': 5000.0,
                'average_value': 500.0,
                'min_value': 100.0,
                'max_value': 900.0
            },
            'B': {...}
        }
        
        # TODO: Implement this method
        """
        # YOUR CODE HERE
        pass
    
    def process_batch(
        self, 
        records: List[Record],
        skip_invalid: bool = True
    ) -> Generator[Record, None, None]:
        """
        Process a batch of records through the pipeline.
        
        Pipeline steps:
        1. Validate record (skip if invalid and skip_invalid=True)
        2. Transform record
        3. Cache record by id
        4. Update processed_count or error_count
        5. Yield transformed record
        
        Args:
            records: List of records to process
            skip_invalid: If True, skip invalid records. If False, raise ValueError
            
        Yields:
            Transformed valid records
            
        Raises:
            ValueError: If skip_invalid=False and invalid record found
            
        # TODO: Implement this method using a generator
        """
        # YOUR CODE HERE
        pass
    
    def get_cached_record(self, record_id: int) -> Optional[Record]:
        """
        Retrieve a record from cache by ID.
        
        Args:
            record_id: ID of record to retrieve
            
        Returns:
            Cached Record or None if not found
        """
        return self._cache.get(record_id)
    
    def get_stats(self) -> Dict[str, int]:
        """
        Get processing statistics.
        
        Returns:
            Dictionary with 'processed' and 'errors' counts
        """
        return {
            'processed': self._processed_count,
            'errors': self._error_count,
            'cached': len(self._cache)
        }
    
    def clear_cache(self) -> None:
        """Clear the record cache."""
        self._cache.clear()


class RecordBuilder:
    """
    Builder pattern for creating Record objects.
    
    Usage:
        record = (RecordBuilder()
            .with_id(1)
            .with_name("Test")
            .with_value(100.0)
            .with_category("A")
            .build())
    """
    
    def __init__(self):
        self._id: Optional[int] = None
        self._name: str = ""
        self._value: float = 0.0
        self._timestamp: datetime = datetime.now()
        self._category: str = ""
        self._metadata: Dict[str, Any] = {}
    
    def with_id(self, id: int) -> 'RecordBuilder':
        """Set the record ID."""
        self._id = id
        return self
    
    def with_name(self, name: str) -> 'RecordBuilder':
        """Set the record name."""
        self._name = name
        return self
    
    def with_value(self, value: float) -> 'RecordBuilder':
        """Set the record value."""
        self._value = value
        return self
    
    def with_timestamp(self, timestamp: datetime) -> 'RecordBuilder':
        """Set the record timestamp."""
        self._timestamp = timestamp
        return self
    
    def with_category(self, category: str) -> 'RecordBuilder':
        """Set the record category."""
        self._category = category
        return self
    
    def with_metadata(self, key: str, value: Any) -> 'RecordBuilder':
        """Add metadata key-value pair."""
        self._metadata[key] = value
        return self
    
    def build(self) -> Record:
        """
        Build and return the Record object.
        
        Raises:
            ValueError: If required fields are missing (id, name, category)
            
        # TODO: Implement validation and return Record
        """
        # YOUR CODE HERE
        pass


if __name__ == "__main__":
    # Quick test area
    processor = DataProcessor({
        'min_value': 0,
        'max_value': 10000,
        'allowed_categories': ['A', 'B', 'C']
    })
    
    # Test building a record
    try:
        record = (RecordBuilder()
            .with_id(1)
            .with_name("Test Record")
            .with_value(500.0)
            .with_category("A")
            .build())
        print(f"Built record: {record}")
    except Exception as e:
        print(f"Error building record: {e}")
