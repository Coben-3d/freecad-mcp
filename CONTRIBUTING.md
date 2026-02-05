# Contributing to FreeCAD MCP Server

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- FreeCAD installed (for integration tests)
- Git

### Development Setup

1. **Fork and clone the repository**

```bash
git clone https://github.com/yourusername/freecad-mcp.git
cd freecad-mcp
```

2. **Create a virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install in development mode**

```bash
pip install -e ".[dev]"
```

This installs the package in editable mode with all development dependencies.

4. **Verify installation**

```bash
pytest tests/
```

All tests should pass.

---

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Use descriptive branch names:
- `feature/` for new features
- `bugfix/` for bug fixes
- `docs/` for documentation changes
- `test/` for test improvements

### 2. Make Your Changes

Follow the coding standards described below.

### 3. Run Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_server.py -v

# Run with coverage
pytest tests/ --cov=freecad_mcp --cov-report=html
```

### 4. Format Code

```bash
# Format with black
black freecad_mcp/ tests/

# Check with flake8
flake8 freecad_mcp/ tests/

# Type check with mypy
mypy freecad_mcp/
```

### 5. Commit Changes

Use clear, descriptive commit messages:

```bash
git add .
git commit -m "Add feature: description of what you added"
```

Good commit message examples:
- `Add support for cone primitive creation`
- `Fix export_stl handling of empty documents`
- `Update documentation for create_object tool`
- `Add tests for bridge initialization`

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

---

## Coding Standards

### Python Style

- **PEP 8** compliance
- **Line length:** 100 characters (configured in black)
- **Type hints:** Use type hints for all function signatures
- **Docstrings:** Google-style docstrings for all public functions/classes

Example:

```python
def create_box(
    length: float = 10.0,
    width: float = 10.0,
    height: float = 10.0,
    position: Union[Dict[str, float], Tuple[float, float, float], None] = None
) -> str:
    """
    Create a box in FreeCAD.

    Args:
        length: Box length (X dimension)
        width: Box width (Y dimension)
        height: Box height (Z dimension)
        position: Optional position as dict or tuple

    Returns:
        str: Name of the created object

    Raises:
        ValueError: If dimensions are invalid
    """
    # Implementation
```

### Code Organization

- **Modules:** One class per file when possible
- **Imports:** Group imports (stdlib, third-party, local)
- **Constants:** UPPER_CASE for module-level constants
- **Private methods:** Prefix with single underscore `_method()`

### Logging

Use logging instead of print statements:

```python
import logging

logger = logging.getLogger(__name__)

logger.debug("Detailed information for debugging")
logger.info("General informational messages")
logger.warning("Warning messages")
logger.error("Error messages")
```

### Error Handling

- **Catch specific exceptions**, not bare `except:`
- **Provide helpful error messages**
- **Log errors with context**

```python
try:
    result = bridge.create_box(length, width, height)
except ValueError as e:
    logger.error(f"Invalid dimensions: {e}")
    raise
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    raise RuntimeError(f"Failed to create box: {e}")
```

---

## Testing Guidelines

### Writing Tests

- **Test file naming:** `test_*.py`
- **Test function naming:** `test_descriptive_name()`
- **One assertion per test** when possible
- **Use fixtures** for common setup
- **Mock external dependencies** (FreeCAD)

Example:

```python
import pytest
from freecad_mcp.server import MCPServer


def test_server_initialization():
    """Test that server initializes with correct attributes."""
    server = MCPServer()

    assert server is not None
    assert server.freecad_path == "/Applications/FreeCAD.app"


@pytest.mark.asyncio
async def test_async_function():
    """Test async function."""
    result = await some_async_function()
    assert result is not None
```

### Test Coverage

Aim for:
- **Overall:** > 80%
- **Core modules:** > 90%
- **New features:** 100%

Check coverage:

```bash
pytest tests/ --cov=freecad_mcp --cov-report=html
open htmlcov/index.html
```

---

## Adding New Features

### Adding a New Tool

1. **Create tool file**

Create `freecad_mcp/tools/my_new_tool.py`:

```python
"""
Tool for new functionality.
"""

import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)


class MyNewTool:
    """Tool class for new functionality."""

    name = "my_new_tool"
    description = "Does something new"

    input_schema = {
        "type": "object",
        "properties": {
            "param": {
                "type": "string",
                "description": "Parameter description"
            }
        },
        "required": ["param"]
    }

    def __init__(self, bridge: Any):
        self.bridge = bridge

    async def execute(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the tool."""
        # Implementation
        return {
            "success": True,
            "message": "Operation successful",
            "data": {}
        }


async def my_new_tool_handler(bridge: Any, arguments: Dict[str, Any]) -> str:
    """Handler function for compatibility."""
    tool = MyNewTool(bridge)
    result = await tool.execute(arguments)

    if result["success"]:
        return result["message"]
    else:
        raise ValueError(result.get("error", "Unknown error"))
```

2. **Add tests**

Create `tests/test_my_new_tool.py`:

```python
import pytest
from freecad_mcp.tools.my_new_tool import MyNewTool


def test_my_new_tool_attributes():
    """Test tool attributes."""
    assert MyNewTool.name == "my_new_tool"
    assert isinstance(MyNewTool.description, str)
    assert isinstance(MyNewTool.input_schema, dict)
```

3. **Update documentation**

Add documentation to `TOOLS_REFERENCE.md`.

4. **Test tool discovery**

The tool is automatically discovered by the server!

```bash
pytest tests/test_server.py::test_server_tool_discovery -v
```

### Adding a Bridge Method

1. **Add method to bridge**

In `freecad_mcp/freecad_bridge.py`:

```python
def new_method(self, param: str) -> str:
    """
    New method description.

    Args:
        param: Parameter description

    Returns:
        str: Result description
    """
    self._ensure_document()

    # Implementation

    logger.info(f"New method called with {param}")
    return "result"
```

2. **Add tests**

```python
def test_bridge_new_method():
    """Test new bridge method exists."""
    assert hasattr(FreeCADBridge, 'new_method')
```

3. **Update documentation**

Add to `BRIDGE_API.md`.

---

## Documentation

### Updating Documentation

- **README.md**: User-facing documentation
- **ARCHITECTURE.md**: Technical architecture
- **BRIDGE_API.md**: Bridge API reference
- **TOOLS_REFERENCE.md**: Tools API reference
- **TESTING.md**: Testing guide

### Writing Documentation

- Use **clear, concise language**
- Include **code examples**
- Add **screenshots** where helpful
- Keep **table of contents** updated

---

## Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new features
3. **Ensure all tests pass**
4. **Format code** with black
5. **Write descriptive PR title**
6. **Fill out PR template**

### PR Checklist

- [ ] Tests pass locally
- [ ] Code is formatted with black
- [ ] Type hints are added
- [ ] Docstrings are complete
- [ ] Documentation is updated
- [ ] Changelog is updated (if applicable)

---

## Code Review Process

### As a Contributor

- **Be responsive** to feedback
- **Ask questions** if unclear
- **Update PR** based on feedback
- **Be patient** with reviewers

### As a Reviewer

- **Be constructive** in feedback
- **Explain reasoning** for suggestions
- **Approve** when ready
- **Be timely** in reviews

---

## Reporting Issues

### Bug Reports

Include:
- **Python version**
- **FreeCAD version**
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Error messages/logs**

### Feature Requests

Include:
- **Use case description**
- **Proposed solution**
- **Alternative solutions considered**

---

## Community

### Communication

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: Questions and general discussion
- **Pull Requests**: Code contributions

### Code of Conduct

- **Be respectful** of others
- **Be constructive** in criticism
- **Be inclusive** and welcoming
- **Focus on what is best** for the community

---

## Release Process

(For maintainers)

1. **Update version** in `setup.py` and `pyproject.toml`
2. **Update CHANGELOG.md**
3. **Tag release**: `git tag v0.2.0`
4. **Build package**: `python -m build`
5. **Upload to PyPI**: `twine upload dist/*`

---

## Questions?

If you have questions, please:

1. Check existing documentation
2. Search existing issues
3. Open a new issue

Thank you for contributing! 🎉
