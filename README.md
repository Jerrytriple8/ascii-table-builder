# ASCII Table Builder

A CLI tool that generates beautifully formatted ASCII/Unicode tables from CSV, JSON, or TSV data.

## Features

- 📊 Multiple input formats: CSV, JSON, TSV
- 🎨 Multiple table styles: ASCII, Unicode box-drawing, Markdown, HTML
- ⚙️ Configurable alignment per column (left, center, right)
- 📏 Auto-detects column widths
- 🌈 Optional color output
- 📋 Reads from files or stdin
- 🔧 Zero external dependencies (Python 3.7+ stdlib only)

## Installation

```bash
# Clone the repository
git clone https://github.com/Jerrytriple8/ascii-table-builder.git
cd ascii-table-builder

# Install (optional)
pip install -e .

# Or just run directly
python ascii_table_builder.py --help
```

## Quick Start

### From CSV file
```bash
python ascii_table_builder.py data.csv
```

### From JSON file
```bash
python ascii_table_builder.py data.json
```

### From stdin (pipe)
```bash
cat data.csv | python ascii_table_builder.py --stdin
echo '[{"name":"Alice","age":30},{"name":"Bob","age":25}]' | python ascii_table_builder.py --stdin --format json
```

### Different table styles
```bash
# ASCII (default)
python ascii_table_builder.py data.csv --style ascii

# Unicode box-drawing
python ascii_table_builder.py data.csv --style unicode

# Markdown
python ascii_table_builder.py data.csv --style markdown

# HTML table
python ascii_table_builder.py data.csv --style html
```

## Table Styles

### ASCII (default)
```
+----------+-----+------------+
| Name     | Age | City       |
+----------+-----+------------+
| Alice    | 30  | New York   |
| Bob      | 25  | London     |
| Charlie  | 35  | Tokyo      |
+----------+-----+------------+
```

### Unicode
```
┌──────────┬─────┬────────────┐
│ Name     │ Age │ City       │
├──────────┼─────┼────────────┤
│ Alice    │ 30  │ New York   │
│ Bob      │ 25  │ London     │
│ Charlie  │ 35  │ Tokyo      │
└──────────┴─────┴────────────┘
```

### Markdown
```
| Name     | Age | City       |
|----------|-----|------------|
| Alice    | 30  | New York   |
| Bob      | 25  | London     |
| Charlie  | 35  | Tokyo      |
```

## CLI Options

```
usage: ascii_table_builder.py [-h] [-f FORMAT] [-s STYLE] [-a ALIGN]
                               [--no-header] [--stdin] [--max-width N]
                               [input]

positional arguments:
  input                 Input file path (CSV, JSON, or TSV)

optional arguments:
  -h, --help            Show help message
  -f, --format FORMAT   Input format: csv, json, tsv (auto-detected if omitted)
  -s, --style STYLE     Table style: ascii, unicode, markdown, html (default: ascii)
  -a, --align ALIGN     Column alignment: l=left, c=center, r=right
                        Comma-separated per column, e.g. "l,r,c"
                        Single value applies to all, e.g. "c"
  --no-header           Treat first row as data, not headers
  --stdin               Read from stdin instead of file
  --max-width N         Maximum column width before truncating (default: 50)
```

## Examples

See the `examples/` directory for sample data files:

```bash
python ascii_table_builder.py examples/users.csv
python ascii_table_builder.py examples/products.json --style unicode
python ascii_table_builder.py examples/servers.tsv --align "l,r,c,c"
```

## As a Python Library

```python
from ascii_table_builder import TableBuilder

builder = TableBuilder(style="unicode")

# From list of dicts
data = [
    {"Name": "Alice", "Age": 30, "City": "New York"},
    {"Name": "Bob", "Age": 25, "City": "London"},
]
print(builder.from_dicts(data))

# From list of lists
headers = ["Name", "Age", "City"]
rows = [["Alice", 30, "New York"], ["Bob", 25, "London"]]
print(builder.from_rows(headers, rows))
```

## License

MIT License. See [LICENSE](LICENSE) for details.
