#!/usr/bin/env python3
"""
ASCII Table Builder - Generate formatted tables from CSV, JSON, or TSV data.

A zero-dependency CLI tool and Python library for creating beautiful
ASCII/Unicode tables from structured data.

Author: Jerrytriple8
License: MIT
"""

import argparse
import csv
import io
import json
import sys
from typing import Any, Dict, List, Optional, Tuple


# Table style definitions
STYLES = {
    "ascii": {
        "horizontal": "-",
        "vertical": "|",
        "corner": "+",
        "header_sep": True,
        "top": True,
        "bottom": True,
    },
    "unicode": {
        "horizontal": "─",
        "vertical": "│",
        "corner_tl": "┌",
        "corner_tr": "┐",
        "corner_bl": "└",
        "corner_br": "┘",
        "cross": "┼",
        "tee_down": "┬",
        "tee_up": "┴",
        "tee_right": "├",
        "tee_left": "┤",
        "header_sep": True,
        "top": True,
        "bottom": True,
    },
    "markdown": {
        "horizontal": "-",
        "vertical": "|",
        "corner": "|",
        "header_sep": True,
        "top": False,
        "bottom": False,
    },
    "html": {
        "type": "html",
    },
}


class TableBuilder:
    """Build formatted ASCII/Unicode tables from structured data."""

    def __init__(self, style: str = "ascii", alignments: Optional[List[str]] = None,
                 max_width: int = 50, show_header: bool = True):
        """
        Initialize the table builder.

        Args:
            style: Table style - 'ascii', 'unicode', 'markdown', or 'html'
            alignments: List of alignments per column ('l', 'c', 'r')
            max_width: Maximum column width before truncating
            show_header: Whether to display the header row
        """
        if style not in STYLES:
            raise ValueError(f"Unknown style '{style}'. Choose from: {', '.join(STYLES.keys())}")
        self.style = style
        self.alignments = alignments or []
        self.max_width = max_width
        self.show_header = show_header

    def from_dicts(self, data: List[Dict[str, Any]]) -> str:
        """Build a table from a list of dictionaries."""
        if not data:
            return "(empty table)"
        headers = list(data[0].keys())
        rows = [[str(row.get(h, "")) for h in headers] for row in data]
        return self.from_rows(headers, rows)

    def from_rows(self, headers: List[str], rows: List[List[Any]]) -> str:
        """Build a table from headers and row data."""
        headers = [str(h) for h in headers]
        rows = [[str(cell) for cell in row] for row in rows]

        # Calculate column widths
        widths = self._calculate_widths(headers, rows)

        # Apply alignments
        alignments = self._get_alignments(len(headers))

        if self.style == "html":
            return self._render_html(headers, rows, widths, alignments)
        elif self.style == "markdown":
            return self._render_markdown(headers, rows, widths, alignments)
        elif self.style == "unicode":
            return self._render_unicode(headers, rows, widths, alignments)
        else:
            return self._render_ascii(headers, rows, widths, alignments)

    def _calculate_widths(self, headers: List[str], rows: List[List[Any]]) -> List[int]:
        """Calculate the width of each column."""
        widths = [len(h) for h in headers]
        for row in rows:
            for i, cell in enumerate(row):
                if i < len(widths):
                    widths[i] = max(widths[i], len(str(cell)))
                else:
                    widths.append(len(str(cell)))
        # Apply max width
        widths = [min(w, self.max_width) for w in widths]
        return widths

    def _get_alignments(self, num_cols: int) -> List[str]:
        """Get alignment for each column."""
        if not self.alignments:
            return ["l"] * num_cols
        if len(self.alignments) == 1:
            return self.alignments * num_cols
        result = list(self.alignments)
        while len(result) < num_cols:
            result.append("l")
        return result[:num_cols]

    def _align_text(self, text: str, width: int, alignment: str) -> str:
        """Align text within a cell."""
        text = text[:self.max_width]
        if alignment == "c":
            return text.center(width)
        elif alignment == "r":
            return text.rjust(width)
        else:
            return text.ljust(width)

    def _render_ascii(self, headers: List[str], rows: List[List[Any]],
                      widths: List[int], alignments: List[str]) -> str:
        """Render table in ASCII style."""
        lines = []

        # Top border
        separator = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
        lines.append(separator)

        # Header
        if self.show_header:
            header_cells = [
                " " + self._align_text(headers[i], widths[i], alignments[i]) + " "
                for i in range(len(headers))
            ]
            lines.append("|" + "|".join(header_cells) + "|")
            lines.append(separator)

        # Data rows
        for row in rows:
            cells = []
            for i in range(len(widths)):
                cell = row[i] if i < len(row) else ""
                cells.append(" " + self._align_text(cell, widths[i], alignments[i]) + " ")
            lines.append("|" + "|".join(cells) + "|")

        # Bottom border
        lines.append(separator)

        return "\n".join(lines)

    def _render_unicode(self, headers: List[str], rows: List[List[Any]],
                        widths: List[int], alignments: List[str]) -> str:
        """Render table in Unicode box-drawing style."""
        lines = []

        # Top border
        top = "┌" + "┬".join("─" * (w + 2) for w in widths) + "┐"
        lines.append(top)

        # Header
        if self.show_header:
            header_cells = [
                " " + self._align_text(headers[i], widths[i], alignments[i]) + " "
                for i in range(len(headers))
            ]
            lines.append("│" + "│".join(header_cells) + "│")

            # Header separator
            sep = "├" + "┼".join("─" * (w + 2) for w in widths) + "┤"
            lines.append(sep)

        # Data rows
        for row in rows:
            cells = []
            for i in range(len(widths)):
                cell = row[i] if i < len(row) else ""
                cells.append(" " + self._align_text(cell, widths[i], alignments[i]) + " ")
            lines.append("│" + "│".join(cells) + "│")

        # Bottom border
        bottom = "└" + "┴".join("─" * (w + 2) for w in widths) + "┘"
        lines.append(bottom)

        return "\n".join(lines)

    def _render_markdown(self, headers: List[str], rows: List[List[Any]],
                         widths: List[int], alignments: List[str]) -> str:
        """Render table in Markdown format."""
        lines = []

        # Header
        if self.show_header:
            header_cells = [
                " " + self._align_text(headers[i], widths[i], alignments[i]) + " "
                for i in range(len(headers))
            ]
            lines.append("|" + "|".join(header_cells) + "|")

            # Separator with alignment indicators
            sep_cells = []
            for i, w in enumerate(widths):
                a = alignments[i] if i < len(alignments) else "l"
                if a == "c":
                    sep_cells.append(":" + "-" * w + ":")
                elif a == "r":
                    sep_cells.append("-" * (w + 1) + ":")
                else:
                    sep_cells.append("-" * (w + 2))
            lines.append("|" + "|".join(sep_cells) + "|")

        # Data rows
        for row in rows:
            cells = []
            for i in range(len(widths)):
                cell = row[i] if i < len(row) else ""
                cells.append(" " + self._align_text(cell, widths[i], alignments[i]) + " ")
            lines.append("|" + "|".join(cells) + "|")

        return "\n".join(lines)

    def _render_html(self, headers: List[str], rows: List[List[Any]],
                     widths: List[int], alignments: List[str]) -> str:
        """Render table as HTML."""
        align_map = {"l": "left", "c": "center", "r": "right"}
        lines = ['<table border="1">']

        # Header
        if self.show_header:
            lines.append("  <thead>")
            lines.append("    <tr>")
            for i, h in enumerate(headers):
                a = align_map.get(alignments[i], "left") if i < len(alignments) else "left"
                lines.append(f'      <th align="{a}">{h}</th>')
            lines.append("    </tr>")
            lines.append("  </thead>")

        # Body
        lines.append("  <tbody>")
        for row in rows:
            lines.append("    <tr>")
            for i in range(len(widths)):
                cell = row[i] if i < len(row) else ""
                a = align_map.get(alignments[i], "left") if i < len(alignments) else "left"
                lines.append(f'      <td align="{a}">{cell}</td>')
            lines.append("    </tr>")
        lines.append("  </tbody>")
        lines.append("</table>")

        return "\n".join(lines)


def detect_format(content: str) -> str:
    """Auto-detect the input format."""
    stripped = content.strip()
    if stripped.startswith("[") or stripped.startswith("{"):
        return "json"
    if "\t" in stripped.split("\n")[0]:
        return "tsv"
    return "csv"


def parse_input(content: str, fmt: str, no_header: bool = False) -> Tuple[List[str], List[List[str]]]:
    """Parse input content into headers and rows."""
    if fmt == "json":
        data = json.loads(content)
        if isinstance(data, list) and len(data) > 0:
            if isinstance(data[0], dict):
                headers = list(data[0].keys())
                rows = [[str(item.get(h, "")) for h in headers] for item in data]
                return headers, rows
            elif isinstance(data[0], list):
                if no_header:
                    headers = [f"Col {i+1}" for i in range(len(data[0]))]
                    return headers, data
                else:
                    return [str(h) for h in data[0]], [[str(c) for c in r] for r in data[1:]]
        raise ValueError("JSON must be a list of objects or list of lists")

    elif fmt == "tsv":
        reader = csv.reader(io.StringIO(content), delimiter="\t")
        rows = list(reader)
        if no_header:
            headers = [f"Col {i+1}" for i in range(len(rows[0]))]
            return headers, rows
        return rows[0], rows[1:]

    else:  # csv
        reader = csv.reader(io.StringIO(content))
        rows = list(reader)
        if not rows:
            return [], []
        if no_header:
            headers = [f"Col {i+1}" for i in range(len(rows[0]))]
            return headers, rows
        return rows[0], rows[1:]


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Generate formatted ASCII/Unicode tables from CSV, JSON, or TSV data.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s data.csv                        Read CSV file
  %(prog)s data.json --style unicode       JSON with Unicode style
  %(prog)s data.tsv --align "l,r,c"        TSV with mixed alignment
  cat data.csv | %(prog)s --stdin          Read from stdin
  echo '[{"a":1}]' | %(prog)s --stdin -f json
        """
    )
    parser.add_argument("input", nargs="?", help="Input file path (CSV, JSON, or TSV)")
    parser.add_argument("-f", "--format", choices=["csv", "json", "tsv"],
                        help="Input format (auto-detected if omitted)")
    parser.add_argument("-s", "--style", choices=["ascii", "unicode", "markdown", "html"],
                        default="ascii", help="Table style (default: ascii)")
    parser.add_argument("-a", "--align", type=str, default="",
                        help='Column alignment: l=left, c=center, r=right. '
                             'Comma-separated per column (e.g., "l,r,c") or single value for all')
    parser.add_argument("--no-header", action="store_true",
                        help="Treat first row as data, not headers")
    parser.add_argument("--stdin", action="store_true",
                        help="Read from stdin instead of file")
    parser.add_argument("--max-width", type=int, default=50,
                        help="Maximum column width before truncating (default: 50)")

    args = parser.parse_args()

    # Read input
    if args.stdin or args.input is None:
        if sys.stdin.isatty() and args.input is None:
            parser.error("No input provided. Use --stdin to read from pipe or provide a file path.")
        content = sys.stdin.read()
    else:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            print(f"Error: File '{args.input}' not found.", file=sys.stderr)
            sys.exit(1)
        except IOError as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)

    if not content.strip():
        print("Error: Empty input.", file=sys.stderr)
        sys.exit(1)

    # Detect format
    fmt = args.format or detect_format(content)

    # Parse alignment
    alignments = []
    if args.align:
        alignments = [a.strip().lower() for a in args.align.split(",")]
        for a in alignments:
            if a not in ("l", "c", "r"):
                print(f"Error: Invalid alignment '{a}'. Use 'l', 'c', or 'r'.", file=sys.stderr)
                sys.exit(1)

    # Parse and render
    try:
        headers, rows = parse_input(content, fmt, args.no_header)
    except (json.JSONDecodeError, ValueError, csv.Error) as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        sys.exit(1)

    builder = TableBuilder(
        style=args.style,
        alignments=alignments,
        max_width=args.max_width,
        show_header=not args.no_header or True,
    )

    output = builder.from_rows(headers, rows)
    print(output)


if __name__ == "__main__":
    main()
