"""
Setup configuration for carm-web-scraper package.

This file tells pip:
1. What this package is
2. What dependencies it needs
3. How to install it

When you do: pip install git+https://github.com/.../carm-web-scraper.git
It will automatically install all the dependencies listed here!
"""

from setuptools import setup, find_packages

# Read the README for the long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="carm-web-scraper",
    version="0.1.0",
    author="Justin @ Carm Visuals",
    author_email="justin@carmvisuals.com",
    description="Reusable web scraping utilities for CarmVisuals services",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/carm-web-scraper",
    
    # This finds all Python packages in the project
    packages=find_packages(exclude=["tests", "examples"]),
    
    # Python version requirement
    python_requires=">=3.11",
    
    # DEPENDENCIES - These install automatically!
    install_requires=[
        # External dependencies (from PyPI)
        "beautifulsoup4>=4.12.0",      # HTML parsing
        "selenium>=4.10.0",             # JavaScript rendering
        "requests>=2.31.0",             # HTTP requests
        "lxml>=4.9.0",                  # Fast XML/HTML parsing
        "webdriver-manager>=4.0.0",     # Auto-manage browser drivers
        "pydantic>=2.5.0",              # Data validation
        "python-dotenv>=1.0.0",         # Environment variables
    ],
    
    # Optional dependencies for development
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "black>=23.12.0",           # Code formatting
            "flake8>=6.1.0",            # Code linting
            "mypy>=1.7.0",              # Type checking
        ],
        "test": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "pytest-mock>=3.12.0",
        ]
    },
    
    # Package classifiers (metadata)
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    
    # Command-line tools
    entry_points={
        'console_scripts': [
            'carm-scraper=carm_web_scraper.cli:main',
        ],
    },
)
