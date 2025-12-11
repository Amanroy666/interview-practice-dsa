# 🎯 Interview Preparation Guide
## BCT Consulting - MLOps/Data Engineering Role

Based on the job description, here's your targeted preparation guide.

---

## 📋 Role Requirements Analysis

### Primary Skills Required:
1. **Databricks, Delta Lake, Unity Catalog, PySpark**
2. **MLflow** (tracking, registry, deployment, monitoring)
3. **CI/CD with GitHub Actions + pytest**

### Your Relevant Experience (from resume):
✅ Built comprehensive Databricks lakehouse on AWS with Unity Catalog
✅ Implemented medallion architecture (Bronze-Silver-Gold) on Delta Lake
✅ MLOps pipeline with MLflow tracking 100+ experiments
✅ CI/CD with GitHub Actions, pytest, Docker
✅ Production LLM serving infrastructure

---

## 🗣️ Key Interview Talking Points

### 1. Databricks & Delta Lake Experience

**Question: "Tell me about your experience with Databricks"**

```
"In my current role at Omfys, I architected a comprehensive Databricks 
lakehouse on AWS. Key highlights:

1. Unity Catalog for centralized governance across 8 teams
2. Medallion architecture (Bronze-Silver-Gold) for data quality
3. Auto Loader for incremental ingestion of 500K+ sensor events/minute
4. Z-ordering optimization reducing query times by 65%
5. Time-travel queries for data auditing and debugging

I deployed this in a secure VPC with private subnets, NAT gateways, 
and fine-grained IAM roles, reducing idle resource costs by 35%."
```

### 2. MLflow Experience

**Question: "How have you used MLflow in production?"**

```
"I implemented an end-to-end MLOps pipeline for demand forecasting:

1. TRACKING: Logged 100+ experiment runs with hyperparameters, 
   metrics (MAPE 8.5%), and artifacts

2. REGISTRY: Built automated promotion workflow with staging/production 
   gates based on performance thresholds

3. DEPLOYMENT: Used MLflow models with FastAPI containers on Kubernetes
   with auto-scaling

4. MONITORING: Set up drift detection (PSI, KL divergence) that 
   triggers automatic retraining

The system achieved 95% accuracy with zero-downtime deployments 
using blue-green strategy."
```

### 3. CI/CD with GitHub Actions

**Question: "Describe your CI/CD pipeline"**

```
"I established GitOps-based CI/CD for ML models with GitHub Actions:

Pipeline stages:
1. Lint & Format: black, flake8, mypy
2. Unit Tests: pytest with 90%+ coverage
3. Integration Tests: Against staging environment
4. Security Scan: Trivy for container vulnerabilities
5. Build: Docker multi-stage builds
6. Deploy: Blue-green deployment to Kubernetes

Results:
- 95% reduction in manual deployment effort
- Zero-downtime releases
- 3x deployment frequency per week
```

---

## 🧪 pytest Best Practices for Interview

### Structure Your Tests Like This:

```python
# test_pipeline.py
import pytest
from unittest.mock import Mock, patch

class TestDataProcessor:
    """Group related tests in a class."""
    
    @pytest.fixture
    def processor(self):
        """Setup fixture for tests."""
        return DataProcessor(config={'min_value': 0, 'max_value': 1000})
    
    def test_validate_valid_record(self, processor):
        """Test validation with valid input."""
        record = {'id': 'test1', 'value': 500}
        assert processor.validate(record) is True
    
    def test_validate_invalid_value(self, processor):
        """Test validation catches out-of-range values."""
        record = {'id': 'test1', 'value': 9999}
        assert processor.validate(record) is False
    
    @pytest.mark.parametrize("value,expected", [
        (0, True),      # Min boundary
        (1000, True),   # Max boundary
        (-1, False),    # Below min
        (1001, False),  # Above max
    ])
    def test_validate_boundaries(self, processor, value, expected):
        """Parametrized boundary testing."""
        record = {'id': 'test', 'value': value}
        assert processor.validate(record) == expected
    
    @patch('module.external_service')
    def test_with_mock(self, mock_service, processor):
        """Test with mocked external dependency."""
        mock_service.return_value = {'status': 'ok'}
        result = processor.call_external()
        assert result['status'] == 'ok'
        mock_service.assert_called_once()
```

### Key pytest Features to Know:

```python
# Fixtures with different scopes
@pytest.fixture(scope="module")  # Once per module
@pytest.fixture(scope="session") # Once per test session

# Skip tests conditionally
@pytest.mark.skip(reason="Not implemented yet")
@pytest.mark.skipif(sys.version_info < (3, 9), reason="Requires Python 3.9+")

# Expected failures
@pytest.mark.xfail(reason="Known bug, fix pending")

# Custom markers for filtering
@pytest.mark.slow
@pytest.mark.integration

# Run specific markers
# pytest -m "not slow" - skip slow tests
# pytest -m integration - only integration tests
```

---

## 💡 GitHub Actions Workflow Example

Show you can write production-quality workflows:

```yaml
# .github/workflows/ml-pipeline.yml
name: ML Pipeline CI/CD

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          cache: 'pip'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-dev.txt
      
      - name: Lint
        run: |
          black --check .
          flake8 .
          mypy .
      
      - name: Run tests with coverage
        run: |
          pytest --cov=src --cov-report=xml --cov-fail-under=80
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Build Docker image
        run: docker build -t ml-service:${{ github.sha }} .
      
      - name: Scan for vulnerabilities
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: ml-service:${{ github.sha }}

  deploy:
    needs: build
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to staging
        run: |
          # Deployment commands
          kubectl apply -f k8s/deployment.yaml
```

---

## 🎤 Questions YOU Should Ask

1. **About the role:**
   - "What does a typical day look like for someone in this position?"
   - "What are the biggest data challenges Bestsellers Innovation hub is facing?"

2. **About the tech stack:**
   - "What version of Databricks are you using? DBR version?"
   - "Are you using Databricks Unity Catalog, or legacy HMS?"
   - "What's your current model monitoring setup?"

3. **About the team:**
   - "How is the data team structured?"
   - "How do data engineers collaborate with data scientists?"

4. **About growth:**
   - "What does success look like in the first 6 months?"
   - "What learning opportunities are available?"

---

## ⚡ Quick Technical Refreshers

### PySpark Common Operations
```python
# Read Delta
df = spark.read.format("delta").load("/path/to/table")

# Write with partitioning
df.write.format("delta") \
    .partitionBy("date") \
    .mode("overwrite") \
    .save("/path/to/table")

# Merge (Upsert)
from delta.tables import DeltaTable

delta_table = DeltaTable.forPath(spark, "/path/to/table")
delta_table.merge(
    updates_df.alias("updates"),
    "target.id = updates.id"
).whenMatchedUpdateAll() \
 .whenNotMatchedInsertAll() \
 .execute()

# Z-ORDER for query optimization
spark.sql("OPTIMIZE table_name ZORDER BY (column1, column2)")
```

### MLflow Basics
```python
import mlflow

# Start run
with mlflow.start_run():
    # Log parameters
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_param("batch_size", 32)
    
    # Train model
    model = train(...)
    
    # Log metrics
    mlflow.log_metric("accuracy", 0.95)
    mlflow.log_metric("loss", 0.05)
    
    # Log model
    mlflow.sklearn.log_model(model, "model")
    
    # Log artifacts
    mlflow.log_artifact("plots/confusion_matrix.png")

# Register model
mlflow.register_model(
    f"runs:/{run_id}/model",
    "production-model"
)
```

---

## 📅 7-Day Interview Prep Schedule

| Day | Focus | Time |
|-----|-------|------|
| Day 1 | Type 1 DSA (Easy) | 2-3 hrs |
| Day 2 | Type 1 DSA (Medium) + PySpark review | 2-3 hrs |
| Day 3 | Type 2 Code Completion | 2-3 hrs |
| Day 4 | Type 3 Tasks + MLflow practice | 2-3 hrs |
| Day 5 | Type 3 Tasks + GitHub Actions | 2-3 hrs |
| Day 6 | Mixed practice + Mock interviews | 3-4 hrs |
| Day 7 | Review weak areas + Rest | 1-2 hrs |

---

## 🚀 Final Tips

1. **Think out loud** - Explain your reasoning
2. **Start simple** - Get working code first, then optimize
3. **Ask clarifying questions** - Shows thoroughness
4. **Handle edge cases** - Empty inputs, null values, etc.
5. **Write tests** - They care about pytest!
6. **Be honest** - If you don't know something, say so

Good luck with your interview! 🎯
