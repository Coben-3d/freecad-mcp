"""
Main entry point for the FreeCAD MCP server.
Run with: python -m freecad_mcp
"""

import asyncio
import logging
import os
from .server import MCPServer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


async def async_main() -> None:
    """Async main function to run the server."""
    # Get FreeCAD path from environment or use default
    freecad_path = os.environ.get("FREECAD_PATH", "/Applications/FreeCAD.app")

    # Create and start server
    server = MCPServer(freecad_path=freecad_path)

    try:
        await server.start()
    finally:
        await server.shutdown()


def main() -> None:
    """Main entry point for the FreeCAD MCP server."""
    logger.info("Starting FreeCAD MCP Server...")

    try:
        asyncio.run(async_main())
    except KeyboardInterrupt:
        logger.info("Server shutdown requested")
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
