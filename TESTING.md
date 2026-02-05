# Testing Guide for FreeCAD MCP Server

Complete guide for testing the FreeCAD MCP Server.

## Test Suite Overview

The test suite is organized into three main test files:

1. **test_server.py** - Server initialization and tool discovery tests
2. **test_tools.py** - Tool class and schema validation tests
3. **test_bridge.py** - Bridge initialization and method existence tests

Total: **14 tests** covering core functionality

---

## Running Tests

### Install Test Dependencies

```bash
cd freecad-mcp
source venv/bin/activate
pip install pytest pytest-asyncio
```

### Run All Tests

```bash
pytest tests/
```

### Run Tests Verbosely

```bash
pytest tests/ -v
```

### Run Specific Test File

```bash
pytest tests/test_server.py -v
pytest tests/test_tools.py -v
pytest tests/test_bridge.py -v
```

### Run Specific Test

```bash
pytest tests/test_server.py::test_server_initialization -v
```

### Run Tests with Coverage

```bash
pip install pytest-cov
pytest tests/ --cov=freecad_mcp --cov-report=html
```

---

## Test Files

### test_server.py

Tests the MCP server initialization and configuration.

**Tests:**
- `test_server_initialization` - Verify server initializes with correct attributes
- `test_server_tool_discovery` - Verify tools are discovered correctly
- `test_server_logging_setup` - Verify logging configuration
- `test_create_server_function` - Test legacy create_server function
- `test_create_server_with_custom_path` - Test custom FreeCAD path

**Coverage:**
- Server class initialization
- Tool discovery mechanism
- Logging setup
- Legacy function compatibility

---

### test_tools.py

Tests the MCP tool classes and schemas.

**Tests:**
- `test_create_object_tool_attributes` - Verify CreateObjectTool attributes
- `test_export_file_tool_attributes` - Verify ExportFileTool attributes
- `test_create_object_schema_structure` - Validate JSON schema structure
- `test_export_file_schema_structure` - Validate export schema structure
- `test_create_object_handler_exists` - Verify handler function exists
- `test_export_file_handler_exists` - Verify export handler exists

**Coverage:**
- Tool class structure
- JSON schema validation
- Handler function presence
- Async function verification

---

### test_bridge.py

Tests the FreeCAD bridge functionality.

**Tests:**
- `test_bridge_initialization` - Verify bridge initialization
- `test_bridge_custom_path` - Test custom FreeCAD path
- `test_bridge_methods_exist` - Verify all required methods exist

**Coverage:**
- Bridge initialization
- Custom path handling
- Method presence verification

**Note:** These tests don't require FreeCAD to be installed, they verify structure only.

---

## Test Configuration

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*

addopts =
    -v
    --tb=short
    --strict-markers
    --disable-warnings

markers =
    asyncio: marks tests as async
    integration: marks tests requiring FreeCAD
    unit: marks tests as unit tests

asyncio_mode = auto
minversion = 7.0
```

---

## Test Markers

Use markers to categorize tests:

### Unit Tests

```python
@pytest.mark.unit
def test_something():
    pass
```

Run unit tests only:
```bash
pytest tests/ -m unit
```

### Integration Tests

```python
@pytest.mark.integration
def test_with_freecad():
    # Requires FreeCAD installed
    pass
```

Run integration tests only:
```bash
pytest tests/ -m integration
```

### Async Tests

```python
@pytest.mark.asyncio
async def test_async_function():
    result = await some_async_function()
    assert result is not None
```

---

## Writing New Tests

### Template for Unit Tests

```python
"""
Tests for new functionality.
"""

import pytest
from freecad_mcp.module import SomeClass


def test_class_initialization():
    """Test that class initializes correctly."""
    obj = SomeClass()
    assert obj is not None
    assert hasattr(obj, 'required_attribute')


@pytest.mark.asyncio
async def test_async_method():
    """Test async method."""
    obj = SomeClass()
    result = await obj.async_method()
    assert result == expected_value
```

### Template for Integration Tests

```python
"""
Integration tests requiring FreeCAD.
"""

import pytest


@pytest.mark.integration
def test_with_freecad():
    """Test that requires FreeCAD installation."""
    try:
        from freecad_mcp.freecad_bridge import FreeCADBridge
        bridge = FreeCADBridge()

        # Test functionality
        bridge.create_box(10, 20, 30)

    except ImportError:
        pytest.skip("FreeCAD not installed")
```

---

## Continuous Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: macos-latest

    steps:
    - uses: actions/checkout@v2

    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.10'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest pytest-asyncio pytest-cov

    - name: Run tests
      run: |
        pytest tests/ -v --cov=freecad_mcp
```

---

## Test Results

Current test results:

```
============================= test session starts ==============================
platform darwin -- Python 3.14.2, pytest-9.0.2, pluggy-1.6.0
rootdir: /Users/coben/Documents/MCP Freecad/freecad-mcp
configfile: pytest.ini
plugins: anyio-4.12.1, asyncio-1.3.0

tests/test_bridge.py::test_bridge_initialization PASSED            [  7%]
tests/test_bridge.py::test_bridge_custom_path PASSED               [ 14%]
tests/test_bridge.py::test_bridge_methods_exist PASSED             [ 21%]
tests/test_server.py::test_server_initialization PASSED            [ 28%]
tests/test_server.py::test_server_tool_discovery PASSED            [ 35%]
tests/test_server.py::test_server_logging_setup PASSED             [ 42%]
tests/test_server.py::test_create_server_function PASSED           [ 50%]
tests/test_server.py::test_create_server_with_custom_path PASSED   [ 57%]
tests/test_tools.py::test_create_object_tool_attributes PASSED     [ 64%]
tests/test_tools.py::test_export_file_tool_attributes PASSED       [ 71%]
tests/test_tools.py::test_create_object_schema_structure PASSED    [ 78%]
tests/test_tools.py::test_export_file_schema_structure PASSED      [ 85%]
tests/test_tools.py::test_create_object_handler_exists PASSED      [ 92%]
tests/test_tools.py::test_export_file_handler_exists PASSED        [100%]

============================== 14 passed in 0.29s ==============================
```

**Summary:** ✓ 14/14 tests passed

---

## Debugging Failed Tests

### Run with More Detail

```bash
pytest tests/ -vv
```

### Run with Traceback

```bash
pytest tests/ --tb=long
```

### Run with Print Statements

```bash
pytest tests/ -s
```

### Run Last Failed

```bash
pytest tests/ --lf
```

### Run with PDB on Failure

```bash
pytest tests/ --pdb
```

---

## Test Coverage

### Generate Coverage Report

```bash
pytest tests/ --cov=freecad_mcp --cov-report=term-missing
```

### Generate HTML Coverage Report

```bash
pytest tests/ --cov=freecad_mcp --cov-report=html
open htmlcov/index.html
```

### Coverage Goals

- **Overall:** > 80%
- **Core modules:** > 90%
- **Tools:** > 85%
- **Bridge:** > 75% (FreeCAD dependency)

---

## Best Practices

1. **Write tests first** - TDD approach when adding features
2. **One assertion per test** - Keep tests focused
3. **Use descriptive names** - Test names should explain what they test
4. **Mock external dependencies** - Don't rely on FreeCAD for unit tests
5. **Test edge cases** - Include error conditions and boundary values
6. **Keep tests fast** - Unit tests should run in milliseconds
7. **Isolate tests** - Each test should be independent

---

## Troubleshooting

### ImportError: No module named 'freecad_mcp'

```bash
# Make sure you're in the project directory
cd freecad-mcp
# Install in editable mode
pip install -e .
```

### Tests fail with "FreeCAD not found"

This is expected for bridge initialization tests. The tests handle this gracefully:

```python
try:
    bridge = FreeCADBridge()
except ImportError as e:
    assert "FreeCAD not found" in str(e)
```

### Async tests not running

Install pytest-asyncio:
```bash
pip install pytest-asyncio
```

---

## Future Test Additions

Potential tests to add:

1. **Integration tests** - Full workflow with FreeCAD
2. **Performance tests** - Benchmark tool execution
3. **Stress tests** - Multiple concurrent operations
4. **Error handling tests** - Verify proper error messages
5. **Compatibility tests** - Different FreeCAD versions

---

## Manual Testing

### Test 1: Manual Script Test

Run the manual test script to verify the server works end-to-end:

```bash
python test_manual.py
```

**Expected output:**

```
🚀 Testing FreeCAD MCP Server...

📋 Available tools:
  - create_object
  - export_file

📦 Creating a test box...
  Result: {'success': True, 'message': 'Box created successfully', 'data': {...}}

💾 Exporting to STEP...
  Result: {'success': True, 'message': 'Exported to /tmp/test_box.step', 'data': {...}}

✅ Tests completed!
```

**What this tests:**
- Server initialization
- Tool discovery
- Tool execution (create_object)
- Tool execution (export_file)
- File creation

**Verify the result:**
```bash
ls -lh /tmp/test_box.step
```

You should see a STEP file created with the exported geometry.

---

## Claude Desktop Integration

### Test 2: Configure Claude Desktop

To use the FreeCAD MCP server with Claude Desktop:

#### 1. Install the package

```bash
cd freecad-mcp
source venv/bin/activate
pip install -e .
```

#### 2. Configure Claude Desktop

Edit or create the Claude Desktop configuration file:

```bash
nano ~/Library/Application\ Support/Claude/claude_desktop_config.json
```

Add the FreeCAD MCP server configuration:

```json
{
  "mcpServers": {
    "freecad": {
      "command": "python",
      "args": ["-m", "freecad_mcp"],
      "env": {
        "FREECAD_PATH": "/Applications/FreeCAD.app"
      }
    }
  }
}
```

**Configuration options:**

- `command`: The Python interpreter to use (use full path if needed)
- `args`: Arguments to launch the MCP server
- `env.FREECAD_PATH`: Path to your FreeCAD installation

#### 3. Restart Claude Desktop

```bash
killall Claude
open /Applications/Claude.app
```

#### 4. Test in Claude

Once Claude Desktop restarts, you can test the integration with these example prompts:

**Example 1: Create a simple cube**
```
Create a 10x10x10mm cube in FreeCAD and export it to ~/Desktop/cube.step
```

**Example 2: Create a cylinder**
```
Create a cylinder in FreeCAD with radius 5mm and height 20mm, then export it as STL to ~/Desktop/cylinder.stl
```

**Example 3: Create multiple objects**
```
Create the following objects in FreeCAD:
1. A box 50x50x50mm
2. A cylinder radius 10mm, height 30mm
3. A sphere radius 15mm

Then export the document to ~/Desktop/shapes.step
```

**Expected behavior:**
- Claude will use the `freecad` MCP tools
- You'll see the tool calls in Claude's response
- Files will be created at the specified paths
- Claude will confirm success

#### 5. Verify Tool Availability

When Claude Desktop starts with the server configured, you should see the FreeCAD tools available. You can ask Claude:

```
What FreeCAD tools do you have available?
```

Claude should respond with information about the `create_object` and `export_file` tools.

---

## Troubleshooting Claude Desktop Integration

### Server Not Starting

Check the Claude Desktop logs:

```bash
tail -f ~/Library/Application\ Support/Claude/logs/mcp*.log
```

Or check the FreeCAD MCP server logs:

```bash
tail -f ~/.freecad-mcp/server.log
```

### Python Not Found

If Claude can't find Python, use the full path in the config:

```json
{
  "mcpServers": {
    "freecad": {
      "command": "/Users/coben/Documents/MCP Freecad/freecad-mcp/venv/bin/python",
      "args": ["-m", "freecad_mcp"],
      "env": {
        "FREECAD_PATH": "/Applications/FreeCAD.app"
      }
    }
  }
}
```

### FreeCAD Not Found

Verify your FreeCAD installation path:

```bash
ls -la /Applications/FreeCAD.app
```

If FreeCAD is installed elsewhere, update the `FREECAD_PATH` in the config.

### Tools Not Available

1. Check that the package is installed:
   ```bash
   pip list | grep freecad-mcp
   ```

2. Test the server manually:
   ```bash
   python -m freecad_mcp
   ```

3. Verify tools are discovered:
   ```bash
   python -c "from freecad_mcp.server import MCPServer; s = MCPServer(); print(s.list_tools())"
   ```

---

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-asyncio Documentation](https://pytest-asyncio.readthedocs.io/)
- [Python Testing Best Practices](https://docs.python-guide.org/writing/tests/)
- [Model Context Protocol Documentation](https://modelcontextprotocol.io/)
- [Claude Desktop MCP Configuration](https://docs.anthropic.com/claude/docs/mcp)
