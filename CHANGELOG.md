# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Support for additional primitive shapes (cone, torus)
- Boolean operations (union, difference, intersection)
- 2D sketch creation
- Extrusion operations
- Linux and Windows support
- GUI viewer integration

## [0.1.0] - 2026-02-05

### Added
- Initial release of FreeCAD MCP Server
- MCP server with automatic tool discovery
- FreeCAD bridge with connection management
- Document management (create, save, close)
- Create 3D objects (box, cylinder, sphere)
- Position support (dict and tuple formats)
- Export to STEP, STL, and OBJ formats
- Comprehensive logging (console + file)
- Complete test suite (14 tests, 100% pass rate)
- Full documentation suite:
  - README.md - User guide
  - ARCHITECTURE.md - Technical architecture
  - BRIDGE_API.md - Bridge API reference
  - TOOLS_REFERENCE.md - Tools API reference
  - USAGE_EXAMPLES.md - Usage examples
  - TESTING.md - Testing guide
  - CONTRIBUTING.md - Contribution guide
- Example scripts for bridge usage
- Claude Desktop integration support
- Type hints throughout codebase
- Google-style docstrings
- pytest configuration
- Package configuration (setup.py, pyproject.toml)
- MIT License

### Server Features
- MCPServer class with OOP design
- Automatic tool discovery from tools/ directory
- Async/await support
- Graceful shutdown handling
- Logging to ~/.freecad-mcp/server.log
- Environment variable support (FREECAD_PATH)

### Bridge Features
- Automatic FreeCAD detection on macOS
- Multiple search paths for FreeCAD
- Document lifecycle management
- Position format flexibility (dict/tuple)
- Comprehensive error handling
- Method-specific export helpers (export_step, export_stl)

### Tools Features
- Class-based tool architecture
- JSON schema validation
- Standardized response format
- Functional handlers for compatibility
- Detailed error messages

### Testing
- 14 automated tests covering:
  - Server initialization and discovery
  - Tool structure and schemas
  - Bridge methods and initialization
- pytest configuration
- Async test support
- Test coverage tracking

### Documentation
- 2000+ lines of documentation
- Complete API references
- Usage examples
- Testing guide
- Contributing guidelines

### Developer Experience
- Type hints for IDE support
- Clear error messages
- Comprehensive logging
- Easy extensibility
- Well-organized code structure

[Unreleased]: https://github.com/yourusername/freecad-mcp/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/yourusername/freecad-mcp/releases/tag/v0.1.0
