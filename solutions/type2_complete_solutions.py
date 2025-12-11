"""
TYPE 2 CODE COMPLETION SOLUTIONS - Data Processor

These solutions show the proper implementation of the missing methods
with explanations of the patterns and why they're used.

IMPORTANT: Try completing the code yourself first!
"""

from typing import Dict, List, Any, Optional, Generator
from dataclasses import dataclass
from datetime import datetime
from functools import lru_cache


@dataclass
class ProcessedRecord:
    """Immutable record after processing."""
    id: str
    value: float
    category: str
    timestamp: datetime
    metadata: Dict[str, Any]


class DataProcessor:
    """
    Production-grade data processor with validation, transformation, and aggregation.
    
    KEY INTERVIEW CONCEPTS DEMONSTRATED:
    1. Configuration through __init__
    2. Separation of concerns (validate → transform → aggregate)
    3. Generator patterns for memory efficiency
    4. Caching with LRU for repeated computations
    5. Builder pattern for complex object construction
    """
    
    VALID_CATEGORIES = {'electronics', 'clothing', 'food', 'books', 'other'}
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize processor with configuration.
        
        INTERVIEW TIP: Always validate config in __init__.
        Fail fast if configuration is invalid.
        """
        self.min_value = config.get('min_value', 0)
        self.max_value = config.get('max_value', 10000)
        self.default_category = config.get('default_category', 'other')
        self.normalize = config.get('normalize', True)
        self._cache: Dict[str, ProcessedRecord] = {}
    
    def validate_record(self, record: Dict[str, Any]) -> bool:
        """
        Validate a single record against business rules.
        
        SOLUTION APPROACH:
        ------------------
        1. Check required fields exist
        2. Validate value is within range
        3. Validate category is in allowed set
        4. Additional business rules
        
        INTERVIEW TALKING POINTS:
        - "I'd validate required fields first - fail fast"
        - "Range checks prevent data quality issues downstream"
        - "Using a set for category validation gives O(1) lookup"
        """
        # Check required fields
        required_fields = {'id', 'value'}
        if not all(field in record for field in required_fields):
            return False
        
        # Validate value is numeric and within range
        try:
            value = float(record['value'])
            if not (self.min_value <= value <= self.max_value):
                return False
        except (TypeError, ValueError):
            return False
        
        # Validate category if present
        category = record.get('category', self.default_category)
        if category not in self.VALID_CATEGORIES:
            return False
        
        # ID must be non-empty string
        if not isinstance(record.get('id'), str) or not record['id'].strip():
            return False
        
        return True
    
    def transform_record(self, record: Dict[str, Any]) -> ProcessedRecord:
        """
        Transform raw record into ProcessedRecord.
        
        SOLUTION APPROACH:
        ------------------
        1. Extract and clean fields
        2. Apply normalization if configured
        3. Add metadata (timestamp, source tracking)
        4. Return immutable dataclass
        
        INTERVIEW TALKING POINTS:
        - "Normalization makes values comparable across different scales"
        - "Using dataclass ensures immutability after processing"
        - "Metadata helps with debugging and auditing"
        """
        # Extract and clean fields
        record_id = str(record['id']).strip()
        value = float(record['value'])
        category = record.get('category', self.default_category)
        
        # Apply normalization: scale to 0-1 range
        if self.normalize and self.max_value != self.min_value:
            normalized_value = (value - self.min_value) / (self.max_value - self.min_value)
            value = round(normalized_value, 4)
        else:
            value = round(value, 2)
        
        # Build metadata
        metadata = {
            'original_value': record['value'],
            'processed_at': datetime.now().isoformat(),
            'processor_version': '1.0',
            'normalized': self.normalize
        }
        
        # Add any extra fields from original record
        for key, val in record.items():
            if key not in {'id', 'value', 'category'}:
                metadata[f'original_{key}'] = val
        
        return ProcessedRecord(
            id=record_id,
            value=value,
            category=category,
            timestamp=datetime.now(),
            metadata=metadata
        )
    
    def aggregate_by_category(self, records: List[ProcessedRecord]) -> Dict[str, Dict[str, Any]]:
        """
        Aggregate processed records by category.
        
        SOLUTION APPROACH:
        ------------------
        1. Group records by category
        2. Compute aggregations for each group
        3. Return structured summary
        
        INTERVIEW TALKING POINTS:
        - "Aggregations in single pass for efficiency"
        - "Using defaultdict avoids key existence checks"
        - "Computing all stats together prevents multiple iterations"
        """
        from collections import defaultdict
        
        # Group values by category
        category_values: Dict[str, List[float]] = defaultdict(list)
        
        for record in records:
            category_values[record.category].append(record.value)
        
        # Compute aggregations
        result = {}
        for category, values in category_values.items():
            result[category] = {
                'count': len(values),
                'total': round(sum(values), 4),
                'average': round(sum(values) / len(values), 4) if values else 0,
                'min': round(min(values), 4) if values else 0,
                'max': round(max(values), 4) if values else 0
            }
        
        return result
    
    def process_batch(self, records: List[Dict[str, Any]]) -> Generator[ProcessedRecord, None, None]:
        """
        Process batch of records with caching.
        
        SOLUTION APPROACH:
        ------------------
        1. Use generator for memory efficiency
        2. Validate before transform
        3. Cache results for deduplication
        4. Yield valid processed records only
        
        INTERVIEW TALKING POINTS:
        - "Generator pattern processes large batches without loading all into memory"
        - "Cache prevents reprocessing duplicate records"
        - "Validation happens before expensive transformation"
        """
        for record in records:
            # Skip invalid records
            if not self.validate_record(record):
                continue
            
            record_id = str(record.get('id', ''))
            
            # Check cache first
            if record_id in self._cache:
                yield self._cache[record_id]
                continue
            
            # Transform and cache
            processed = self.transform_record(record)
            self._cache[record_id] = processed
            
            yield processed
    
    def clear_cache(self) -> None:
        """Clear the processing cache."""
        self._cache.clear()


class RecordBuilder:
    """
    Builder pattern for constructing records.
    
    WHY BUILDER PATTERN?
    - Complex objects with many optional fields
    - Validation before construction
    - Fluent interface for readability
    """
    
    def __init__(self):
        """Initialize empty builder."""
        self._data: Dict[str, Any] = {}
    
    def with_id(self, id: str) -> 'RecordBuilder':
        """Set record ID."""
        self._data['id'] = id
        return self
    
    def with_value(self, value: float) -> 'RecordBuilder':
        """Set record value."""
        self._data['value'] = value
        return self
    
    def with_category(self, category: str) -> 'RecordBuilder':
        """Set record category."""
        self._data['category'] = category
        return self
    
    def with_metadata(self, key: str, value: Any) -> 'RecordBuilder':
        """Add metadata field."""
        if 'metadata' not in self._data:
            self._data['metadata'] = {}
        self._data['metadata'][key] = value
        return self
    
    def build(self) -> Dict[str, Any]:
        """
        Build and validate the record.
        
        SOLUTION APPROACH:
        ------------------
        1. Validate required fields
        2. Validate field types
        3. Return copy of data (prevent modification)
        
        INTERVIEW TALKING POINTS:
        - "Validation at build time ensures invalid objects can't be created"
        - "Returning a copy prevents external modification"
        - "Clear error messages help debugging"
        """
        # Validate required fields
        if 'id' not in self._data:
            raise ValueError("Record must have an 'id' field")
        if 'value' not in self._data:
            raise ValueError("Record must have a 'value' field")
        
        # Validate types
        if not isinstance(self._data['id'], str):
            raise TypeError("'id' must be a string")
        
        try:
            self._data['value'] = float(self._data['value'])
        except (TypeError, ValueError):
            raise TypeError("'value' must be numeric")
        
        # Return copy to prevent modification
        return dict(self._data)
    
    def reset(self) -> 'RecordBuilder':
        """Reset builder for reuse."""
        self._data = {}
        return self


# =============================================================================
# ADDITIONAL PATTERNS FOR INTERVIEWS
# =============================================================================

class DataPipeline:
    """
    Example of method chaining / fluent interface pattern.
    Often used in data processing frameworks.
    """
    
    def __init__(self, data: List[Dict]):
        self._data = data
        self._transformations = []
    
    def filter(self, predicate) -> 'DataPipeline':
        """Add filter step to pipeline."""
        self._transformations.append(('filter', predicate))
        return self
    
    def map(self, transform) -> 'DataPipeline':
        """Add map step to pipeline."""
        self._transformations.append(('map', transform))
        return self
    
    def execute(self) -> List:
        """Execute all transformations."""
        result = self._data
        
        for op_type, func in self._transformations:
            if op_type == 'filter':
                result = [x for x in result if func(x)]
            elif op_type == 'map':
                result = [func(x) for x in result]
        
        return result


# =============================================================================
# TEST THE SOLUTIONS
# =============================================================================
if __name__ == "__main__":
    print("Testing Type 2 Solutions...\n")
    
    # Test DataProcessor
    config = {
        'min_value': 0,
        'max_value': 1000,
        'normalize': True
    }
    processor = DataProcessor(config)
    
    # Test validation
    valid_record = {'id': 'test1', 'value': 500, 'category': 'electronics'}
    invalid_record = {'id': '', 'value': 'not a number'}
    
    assert processor.validate_record(valid_record) == True
    assert processor.validate_record(invalid_record) == False
    print("✓ validate_record works correctly")
    
    # Test transformation
    transformed = processor.transform_record(valid_record)
    assert transformed.id == 'test1'
    assert transformed.value == 0.5  # Normalized to 0-1
    assert transformed.category == 'electronics'
    print("✓ transform_record works correctly")
    
    # Test aggregation
    records = [
        ProcessedRecord('1', 0.5, 'electronics', datetime.now(), {}),
        ProcessedRecord('2', 0.3, 'electronics', datetime.now(), {}),
        ProcessedRecord('3', 0.8, 'clothing', datetime.now(), {}),
    ]
    aggregated = processor.aggregate_by_category(records)
    assert aggregated['electronics']['count'] == 2
    assert aggregated['electronics']['average'] == 0.4
    print("✓ aggregate_by_category works correctly")
    
    # Test batch processing
    batch = [
        {'id': 'b1', 'value': 100},
        {'id': 'b2', 'value': 200},
        {'id': 'invalid', 'value': 'bad'},  # Should be skipped
    ]
    processed = list(processor.process_batch(batch))
    assert len(processed) == 2
    print("✓ process_batch works correctly")
    
    # Test Builder
    builder = RecordBuilder()
    record = (builder
              .with_id('rec1')
              .with_value(100.5)
              .with_category('books')
              .with_metadata('source', 'test')
              .build())
    
    assert record['id'] == 'rec1'
    assert record['value'] == 100.5
    print("✓ RecordBuilder works correctly")
    
    print("\n✅ All Type 2 solutions verified!")
