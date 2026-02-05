"""
Test script for the FreeCAD MCP Server.

This script tests the server initialization and tool discovery.
"""

import sys
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from freecad_mcp.server import MCPServer

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def test_server_init():
    """Test server initialization."""
    logger.info("Testing server initialization...")

    try:
        server = MCPServer(freecad_path="/Applications/FreeCAD.app")
        logger.info("✓ Server initialized successfully")

        # Test tool discovery
        server._discover_tools()
        logger.info(f"✓ Discovered {len(server.tool_handlers)} tools: {list(server.tool_handlers.keys())}")

        return True

    except Exception as e:
        logger.error(f"✗ Server initialization failed: {e}", exc_info=True)
        return False


def test_logging_setup():
    """Test logging to file setup."""
    logger.info("Testing logging setup...")

    try:
        server = MCPServer()
        server._setup_logging_to_file()

        log_file = Path.home() / ".freecad-mcp" / "server.log"
        if log_file.exists():
            logger.info(f"✓ Log file created at: {log_file}")
            return True
        else:
            logger.error("✗ Log file not created")
            return False

    except Exception as e:
        logger.error(f"✗ Logging setup failed: {e}", exc_info=True)
        return False


def main():
    """Run all tests."""
    logger.info("=" * 60)
    logger.info("FreeCAD MCP Server Test Suite")
    logger.info("=" * 60)

    tests = [
        ("Server Initialization", test_server_init),
        ("Logging Setup", test_logging_setup),
    ]

    results = []
    for test_name, test_func in tests:
        logger.info(f"\nRunning test: {test_name}")
        result = test_func()
        results.append((test_name, result))

    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("Test Results Summary")
    logger.info("=" * 60)

    for test_name, result in results:
        status = "PASSED" if result else "FAILED"
        logger.info(f"{test_name}: {status}")

    passed = sum(1 for _, result in results if result)
    total = len(results)
    logger.info(f"\nTotal: {passed}/{total} tests passed")

    return all(result for _, result in results)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
