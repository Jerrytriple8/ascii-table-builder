"""Setup configuration for ascii-table-builder."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ascii-table-builder",
    version="1.0.0",
    author="Jerrytriple8",
    description="Generate beautifully formatted ASCII/Unicode tables from CSV, JSON, or TSV data",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Jerrytriple8/ascii-table-builder",
    py_modules=["ascii_table_builder"],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "ascii-table=ascii_table_builder:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Text Processing",
        "Topic :: Utilities",
    ],
)
