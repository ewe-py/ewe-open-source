# Contributing to Ewe.py

**Welcome!** Thank you for your interest in contributing to Ewe.py.

This guide will help you contribute effectively to the project.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [Contribution Guidelines](#contribution-guidelines)
5. [Code Standards](#code-standards)
6. [Testing Requirements](#testing-requirements)
7. [Pull Request Process](#pull-request-process)
8. [Issue Guidelines](#issue-guidelines)
9. [Community](#community)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors.

### Our Standards

**Expected Behavior**:
- Be respectful and constructive
- Welcome newcomers
- Focus on what's best for the community
- Show empathy towards others

**Unacceptable Behavior**:
- Harassment or discrimination
- Trolling or insulting comments
- Publishing others' private information
- Any conduct inappropriate in a professional setting

**Enforcement**: Violations will result in temporary or permanent ban from the project.

---

## Getting Started

### Prerequisites

- **Python**: 3.9 or higher
- **Git**: For version control
- **GitHub Account**: For pull requests

### First-Time Contributors

**Good First Issues**: Look for issues labeled `good-first-issue` - these are beginner-friendly.

**Areas to Contribute**:
1. **Documentation**: Improve guides, fix typos
2. **Bug Fixes**: Fix reported bugs
3. **Features**: Implement new features
4. **Tests**: Add or improve tests
5. **Examples**: Create example projects

---

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/ewe-py.git
cd ewe-py

# Add upstream remote
git remote add upstream https://github.com/ewe-py/framework.git
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install development dependencies
pip install -e ".[dev]"

# This installs:
# - ewe-py (editable mode)
# - pytest (testing)
# - black (code formatting)
# - ruff (linting)
# - mypy (type checking)
```

### 4. Verify Setup

```bash
# Run tests
pytest

# Run linter
ruff check .

# Run type checker
mypy ewe

# All should pass ✅
```

---

## Contribution Guidelines

### Branch Naming

**Format**: `<type>/<short-description>`

**Types**:
- `feature/` - New features
- `bugfix/` - Bug fixes
- `docs/` - Documentation changes
- `test/` - Test additions/changes
- `refactor/` - Code refactoring
- `chore/` - Maintenance tasks

**Examples**:
```bash
feature/add-websocket-support
bugfix/fix-cache-expiration
docs/improve-quickstart-guide
test/add-service-lifecycle-tests
```

### Commit Messages

**Format**:
```
<type>: <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (formatting)
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Maintenance

**Example**:
```
feat: add WebSocket support to Router

- Implement WebSocket route decorator
- Add connection lifecycle management
- Add message broadcasting

Closes #123
```

**Rules**:
1. Subject line: Max 50 characters
2. Body: Wrap at 72 characters
3. Use imperative mood ("add" not "added")
4. Reference issues in footer

---

## Code Standards

### 1. Function Length

**Rule**: Maximum 25 lines per function

**Why**: Small functions are easier to understand, test, and maintain.

**Example**:
```python
# ❌ Bad: Too long
async def create_user(email, username, password):
    # 30 lines of validation, creation, email sending
    # TOO LONG!

# ✅ Good: Broken into small functions
async def create_user(email, username, password):
    await _validate_user_data(email, username)
    password_hash = _hash_password(password)
    user = await _save_user(email, username, password_hash)
    await _send_welcome_email(user.id)
    return user
# 6 lines - GOOD!
```

### 2. Naming Conventions

**Files**: `snake_case.py`
```python
user_service.py
auth_routes.py
```

**Classes**: `PascalCase`
```python
class UserService:
class AuthMiddleware:
```

**Functions**: `snake_case`
```python
def get_user(user_id: int):
async def send_email(to: str):
```

**Constants**: `UPPER_SNAKE_CASE`
```python
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
```

### 3. Type Hints

**Rule**: All function signatures must have type hints

```python
# ❌ Bad: No type hints
def get_user(user_id):
    return User.get(id=user_id)

# ✅ Good: Type hints
from typing import Optional

async def get_user(user_id: int) -> Optional[User]:
    return await User.get(id=user_id)
```

### 4. Docstrings

**Rule**: All public functions must have docstrings

**Format**: Google-style

```python
def calculate_total(items: list, tax_rate: float) -> float:
    """
    Calculate total price including tax.
    
    Args:
        items: List of items with prices
        tax_rate: Tax rate as decimal (e.g., 0.1 for 10%)
    
    Returns:
        Total price including tax
    
    Raises:
        ValueError: If tax_rate is negative
    
    Example:
        >>> items = [{"price": 10}, {"price": 20}]
        >>> calculate_total(items, 0.1)
        33.0
    """
    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative")
    
    subtotal = sum(item["price"] for item in items)
    return subtotal * (1 + tax_rate)
```

### 5. Imports

**Rule**: Absolute imports, organized in 3 sections

```python
# 1. Standard library
import os
from datetime import datetime
from typing import Optional

# 2. Third-party packages
from pydantic import BaseModel
from sqlalchemy import Column

# 3. Local imports
from app.models import User
from app.services import AuthService
from ewe.db import Model
```

### 6. Code Quality

**Metrics**:
- Line length: Max 100 characters
- Cyclomatic complexity: Max 5
- Test coverage: Min 80%

**Enforcement**: Automated via CI/CD

---

## Testing Requirements

### 1. Test Coverage

**Rule**: All new code must have tests

**Minimum Coverage**: 80% for new code

### 2. Test Structure

**Location**: `tests/` directory

**Naming**: `test_*.py`

**Example**:
```python
# tests/test_auth_service.py
import pytest
from app.services import AuthService
from app.models import User

@pytest.fixture
async def auth_service():
    """Create auth service for testing"""
    service = AuthService()
    await service.on_start()
    yield service
    await service.on_stop()

@pytest.fixture
async def test_user():
    """Create test user"""
    user = await User.create(
        email="test@example.com",
        username="testuser",
        password_hash="hashed_password"
    )
    yield user
    await user.delete()

class TestAuthService:
    """Test AuthService"""
    
    async def test_authenticate_success(self, auth_service, test_user):
        """Test successful authentication"""
        result = await auth_service.authenticate("testuser", "password")
        assert result["user_id"] == test_user.id
        assert "token" in result
    
    async def test_authenticate_invalid_credentials(self, auth_service):
        """Test authentication with invalid credentials"""
        with pytest.raises(AuthenticationError):
            await auth_service.authenticate("invalid", "wrong")
```

### 3. Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth_service.py

# Run with coverage
pytest --cov=ewe --cov-report=html

# Run specific test
pytest tests/test_auth_service.py::TestAuthService::test_authenticate_success
```

---

## Pull Request Process

### 1. Before Creating PR

**Checklist**:
- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] New tests added for new code
- [ ] Documentation updated
- [ ] Commit messages follow convention
- [ ] Branch is up-to-date with `main`

### 2. Creating PR

**Title Format**: `<type>: <description>`

**Example**: `feat: add WebSocket support`

**Description Template**:
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Changes Made
- Change 1
- Change 2
- Change 3

## Testing
How was this tested?

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] All tests pass
```

### 3. PR Review Process

**Timeline**:
1. **Automated Checks** (5 minutes): Linting, tests, type checking
2. **Initial Review** (1-2 days): Maintainer reviews code
3. **Revisions** (as needed): Address feedback
4. **Final Approval** (1 day): Maintainer approves
5. **Merge** (immediate): PR merged to `main`

**Review Criteria**:
- Code quality
- Test coverage
- Documentation
- Adherence to conventions
- No breaking changes (unless v2.0+)

### 4. After Merge

- Your contribution will be included in the next release
- You'll be added to `CONTRIBUTORS.md`
- You'll receive credit in release notes

---

## Issue Guidelines

### Reporting Bugs

**Template**:
```markdown
## Bug Description
Clear description of the bug

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- Ewe.py version: 1.0.0
- Python version: 3.9.5
- OS: Windows 10

## Additional Context
Any other relevant information
```

### Requesting Features

**Template**:
```markdown
## Feature Description
Clear description of the feature

## Use Case
Why is this feature needed?

## Proposed Solution
How should this work?

## Alternatives Considered
Other approaches you've thought about

## Additional Context
Any other relevant information
```

### Asking Questions

**Use Discussions**: For questions, use GitHub Discussions instead of issues.

**Categories**:
- Q&A: General questions
- Ideas: Feature ideas
- Show and Tell: Share projects using Ewe.py

---

## Community

### Communication Channels

**GitHub Discussions**: Primary communication channel
- Q&A
- Feature discussions
- Show and Tell

**Discord** (coming soon): Real-time chat
- #general: General discussion
- #help: Get help
- #contributors: Contributor chat

**Twitter**: [@ewepy](https://twitter.com/ewepy)
- Framework updates
- Community highlights

### Getting Help

**Stuck?** Here's how to get help:

1. **Check Documentation**: [docs.ewe.py](https://docs.ewe.py)
2. **Search Issues**: Someone may have had the same problem
3. **Ask in Discussions**: Post in GitHub Discussions
4. **Join Discord**: Real-time help from community

### Recognition

**Contributors are recognized**:
- Added to `CONTRIBUTORS.md`
- Mentioned in release notes
- Featured on Twitter (with permission)
- Invited to contributor Discord channel

---

## Development Workflow

### Typical Workflow

```bash
# 1. Sync with upstream
git checkout main
git pull upstream main

# 2. Create feature branch
git checkout -b feature/my-feature

# 3. Make changes
# ... edit code ...

# 4. Run tests
pytest

# 5. Run linter
ruff check .
black .

# 6. Commit changes
git add .
git commit -m "feat: add my feature"

# 7. Push to your fork
git push origin feature/my-feature

# 8. Create pull request on GitHub
```

### Keeping Your Fork Updated

```bash
# Fetch upstream changes
git fetch upstream

# Merge upstream main into your main
git checkout main
git merge upstream/main

# Push to your fork
git push origin main
```

---

## Release Process

### Versioning

**Ewe.py follows Semantic Versioning**:
- `v1.0.0` → `v1.1.0`: New features, no breaking changes
- `v1.1.0` → `v1.1.1`: Bug fixes
- `v1.9.0` → `v2.0.0`: Breaking changes (rare)

### Release Schedule

- **Minor releases** (v1.x.0): Every 2-4 weeks
- **Patch releases** (v1.0.x): As needed for critical bugs
- **Major releases** (v2.0.0): Once per year (if needed)

### Deprecation Policy

**12-Month Notice**: Features are deprecated 12 months before removal

**Example**:
- `v1.5.0` (Jan 2026): `old_function()` deprecated
- `v1.6.0` - `v1.9.0`: Deprecation warnings shown
- `v2.0.0` (Jan 2027): `old_function()` removed

---

## FAQ

### Q: How do I get started?

**A**: Look for issues labeled `good-first-issue`. These are beginner-friendly.

### Q: What if I'm not sure about my contribution?

**A**: Open a draft PR or post in Discussions. We're happy to provide guidance!

### Q: How long does PR review take?

**A**: Usually 1-2 days for initial review. We aim to respond within 48 hours.

### Q: Can I contribute documentation?

**A**: Absolutely! Documentation improvements are always welcome.

### Q: What if my PR is rejected?

**A**: We'll explain why and suggest improvements. Don't be discouraged!

### Q: How do I become a maintainer?

**A**: Consistent, high-quality contributions over 3-6 months. We'll reach out.

---

## License

By contributing to Ewe.py, you agree that your contributions will be licensed under the MIT License.

---

## Thank You!

**Your contributions make Ewe.py better for everyone.**

We appreciate your time and effort in contributing to this project.

**Questions?** Open a discussion or reach out to the maintainers.

**Happy coding!** 🚀
