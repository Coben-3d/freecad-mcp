"""
Setup configuration for FreeCAD MCP Server.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="freecad-mcp",
    version="0.1.0",
    description="Model Context Protocol server for FreeCAD",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Coben-3d",
    author_email="",
    url="https://github.com/Coben-3d/freecad-mcp",
    packages=find_packages(exclude=["tests", "tests.*"]),
    install_requires=[
        "mcp>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "flake8>=6.1.0",
            "mypy>=1.5.0",
        ],
    },
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "freecad-mcp=freecad_mcp.__main__:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: CAD",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: POSIX :: Linux",
        "Framework :: AsyncIO",
    ],
    keywords="freecad mcp model-context-protocol cad 3d-modeling ai claude",
    project_urls={
        "Documentation": "https://github.com/Coben-3d/freecad-mcp#readme",
        "Source": "https://github.com/Coben-3d/freecad-mcp",
        "Bug Reports": "https://github.com/Coben-3d/freecad-mcp/issues",
    },
)
