# 🎯 Python Coding Interview Practice Environment

## For Data Engineer / MLOps / AI Engineer Interviews

This repository is designed to help you practice all 3 types of coding tests commonly asked in technical interviews:

1. **Type 1: DSA + Algorithm Questions** - Pure problem-solving with time/space complexity analysis
2. **Type 2: Fill-in-the-Blanks / Complete the Function** - Working with existing code structure
3. **Type 3: End-to-End Tasks** - File processing, API integration, database operations

---

## 🚀 Quick Start with GitHub Codespaces

### Option 1: Open in Codespace (Recommended)
1. Click the green **"Code"** button on this repository
2. Select **"Codespaces"** tab
3. Click **"Create codespace on main"**
4. Wait 2-3 minutes for environment to build
5. You're ready! All dependencies are pre-installed

### Option 2: Local Development
```bash
git clone https://github.com/YOUR_USERNAME/interview-codespace-practice.git
cd interview-codespace-practice
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

---

## 📁 Repository Structure

```
interview-codespace-practice/
├── .devcontainer/
│   └── devcontainer.json       # Codespace configuration
├── tests/
│   ├── test_type1_dsa/         # DSA problem tests
│   ├── test_type2_complete/    # Fill-in-blank tests
│   └── test_type3_tasks/       # End-to-end task tests
├── problems/
│   ├── type1_dsa/              # DSA problems to solve
│   ├── type2_complete/         # Code completion problems
│   └── type3_tasks/            # Full task problems
├── solutions/                   # Reference solutions (don't peek!)
├── data/                        # Sample data files for tasks
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run tests for specific type
pytest tests/test_type1_dsa/
pytest tests/test_type2_complete/
pytest tests/test_type3_tasks/

# Run specific test file
pytest tests/test_type1_dsa/test_arrays.py

# Run with coverage
pytest --cov=problems --cov-report=html

# Run with verbose output
pytest -v
```

---

## 📝 Interview Tips by Test Type

### Type 1: DSA Problems
**What Interviewers Expect:**
- Clear problem understanding (ask clarifying questions)
- Brute force solution first, then optimize
- Time and Space complexity analysis
- Clean, readable code with proper naming

**How to Approach:**
1. Read problem completely
2. Ask clarifying questions
3. Explain approach verbally BEFORE coding
4. Code the solution
5. Walk through with an example
6. Analyze complexity
7. Discuss potential optimizations

### Type 2: Complete the Code
**What Interviewers Expect:**
- Understanding existing code structure
- Following established patterns
- Type hints and docstrings
- OOP principles when applicable

**How to Approach:**
1. Read the ENTIRE file first
2. Understand what helper functions exist
3. Look at test cases to understand expected behavior
4. Follow the coding style already present
5. Run tests frequently

### Type 3: End-to-End Tasks
**What Interviewers Expect:**
- File I/O handling
- Error handling and edge cases
- API/Database integration
- Clean architecture (classes, functions)
- Memory efficiency for large files

**How to Approach:**
1. Understand the full workflow
2. Break down into smaller functions
3. Handle errors gracefully
4. Use generators for large files
5. Write modular, testable code

---

## 🔧 Common Commands in Interviews

```bash
# Run Python file
python problems/type1_dsa/arrays.py

# Run specific test
pytest tests/test_type1_dsa/test_arrays.py -v

# Check code formatting
black --check problems/

# Format code
black problems/

# Type checking
mypy problems/
```

---

## 📚 OOP Concepts to Remember

Interviewers expect you to use OOP when appropriate:

```python
# Good: Use classes for related functionality
class DataProcessor:
    def __init__(self, config: dict):
        self.config = config
        self._cache = {}
    
    def process(self, data: list) -> list:
        """Process data with caching."""
        pass
    
    @staticmethod
    def validate(item: dict) -> bool:
        """Validate single item."""
        pass
    
    @classmethod
    def from_file(cls, filepath: str) -> 'DataProcessor':
        """Factory method to create from config file."""
        pass
```

---

## 💡 Best Practices Checklist

Before submitting your solution, verify:

- [ ] All tests pass (`pytest`)
- [ ] Code is formatted (`black .`)
- [ ] Type hints are present
- [ ] Docstrings for functions
- [ ] Edge cases handled
- [ ] No hardcoded values
- [ ] Meaningful variable names
- [ ] Comments for complex logic

---

## 🎓 Practice Schedule Recommendation

| Day | Focus Area | Time |
|-----|------------|------|
| Day 1 | Type 1 - Easy DSA | 2 hours |
| Day 2 | Type 1 - Medium DSA | 2 hours |
| Day 3 | Type 2 - Code Completion | 2 hours |
| Day 4 | Type 3 - File Processing | 2 hours |
| Day 5 | Type 3 - API Integration | 2 hours |
| Day 6 | Type 3 - Database Tasks | 2 hours |
| Day 7 | Mixed Practice | 3 hours |

---

## 🆘 Need Help?

1. Check the `solutions/` directory (but try yourself first!)
2. Run tests with `-v` for verbose output
3. Use `ipdb` for debugging: `import ipdb; ipdb.set_trace()`

Good luck with your interviews! 🚀
