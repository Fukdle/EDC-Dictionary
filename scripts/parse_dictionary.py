#!/usr/bin/env python3
"""Convert the raw EROAD Analyst Data Dictionary text export into Markdown.

The source file (``EROAD Analyst Data Dictionary.txt``) is a Word-style export
where every table cell is written on its own physical line, separated by
carriage returns. This script:

* Recovers the structure of the document (glossary, tables, change requests,
  notes).
* Parses each table's rows by recognising the fixed schema
  ``DC name | OData name | Type | Snowflake Type | OData Type | Nullable |
  Description``, where the description cell may span multiple physical lines.
* Emits a clean ``DATA_DICTIONARY.md`` with proper Markdown tables.

Usage::

    python3 scripts/parse_dictionary.py \
        "EROAD Analyst Data Dictionary.txt" DATA_DICTIONARY.md

Run without arguments to use the default paths at the repo root.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Iterable

# ---------------------------------------------------------------------------
# Vocabularies (used to recognise the row schema)
# ---------------------------------------------------------------------------

TYPE_VALUES = {
    "UUID", "TEXT", "NUMERIC", "BOOLEAN", "DATETIME", "DATE",
    "DATE (YEAR)", "TIME (SECONDS)", "TIME (MINUTES)", "TIME (HOURS)",
    "COORDINATE", "JSON", "LIST", "LIST (COORDINATE)", "CURRENCY",
}
SNOWFLAKE_VALUES = {
    "VARCHAR", "NUMBER", "BOOLEAN", "FLOAT", "DATE",
    "DATETIME", "TIMESTAMP_NTZ", "VARIANT", "ARRAY",
}
ODATA_TYPE_VALUES = {
    "String", "Integer", "Boolean", "BigDecimal",
    "Timestamp", "Date", "DateTime", "-", "",
}
NULLABLE_VALUES = {"yes", "no", "-", ""}

# Tables in the order they appear in the source.
TABLE_ORDER = [
    "GENERAL",
    "DIM_DRIVER", "DIM_GROUP", "DIM_GROUP_HAS_DRIVERS",
    "DIM_GROUP_HAS_MACHINES", "DIM_MACHINE_ACTIVATIONS",
    "DIM_MACHINE", "DIM_ORGANISATION", "DIM_GEOFENCE",
    "FACT_GEOFENCE_VISIT", "FACT_DAILY_MACHINE_REPORT",
    "FACT_MACHINE_EVENT", "FACT_MACHINE_MOVEMENT",
    "FACT_LOGBOOK_VIOLATION", "FACT_ELD_VIOLATION",
    "FACT_OVERSPEED_SESSION", "FACT_HARSH_DRIVING_EVENT",
    "FACT_FUEL_TRANSACTION", "FACT_MACHINE_SERVICE",
    "FACT_DRIVER_INSPECTION", "FACT_DEFECT_LOG",
    "FACT_DRIVER_LOG", "FACT_ELD_DRIVER_LOG",
    "FACT_VEHICLE_TRIP", "FACT_DIGITAL_INPUT_EVENT",
]

NAME_RE = re.compile(r"^(?:[A-Z][A-Z0-9_]*|-)$")
COLUMN_HEADER = "Name (Data Connector)"

# ---------------------------------------------------------------------------
# Loading and slicing
# ---------------------------------------------------------------------------


def load_lines(path: Path) -> list[str]:
    """Return the source file as a list of logical lines.

    The Word export uses carriage returns to separate cells, so we normalise
    them to newlines, then strip per-line trailing whitespace. The U+FFFD
    replacement character that appears throughout the export is converted to a
    single space (it is used by the exporter as an in-cell soft separator).
    """
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = raw.replace("\r\n", "\n").replace("\r", "\n").replace("\ufffd", " ")
    return [line.rstrip() for line in raw.split("\n")]


def find_table_starts(lines: list[str]) -> list[tuple[int, str, str | None]]:
    """Return a list of ``(line_index, table_name, friendly_name)`` tuples.

    A line is treated as a table heading when it equals a known table name or
    starts with ``"<table_name> / "``. Headings that appear inside the table
    of contents at the top of the document are excluded by requiring that the
    column header (``Name (Data Connector)``) appear shortly afterwards.
    """
    starts: list[tuple[int, str, str | None]] = []
    seen: set[str] = set()
    for i, line in enumerate(lines):
        text = line.strip()
        for name in TABLE_ORDER:
            if name in seen:
                continue
            if text == name or text.startswith(name + " / "):
                # Confirm the next ~5 non-empty lines lead into a column
                # header — this filters out the TOC bullets at the top.
                tail = [l.strip() for l in lines[i + 1: i + 8] if l.strip()]
                if COLUMN_HEADER in tail:
                    friendly: str | None = None
                    if "/" in text:
                        friendly = text.split("/", 1)[1].strip() or None
                    starts.append((i, name, friendly))
                    seen.add(name)
                break
    return starts


# ---------------------------------------------------------------------------
# Row parsing
# ---------------------------------------------------------------------------


def is_row_start(window: list[str]) -> bool:
    """Return ``True`` if ``window`` (>=6 lines) begins a new field row."""
    if len(window) < 6:
        return False
    dc, _od, typ, sf, odt, nu = window[:6]
    return (
        NAME_RE.match(dc.strip())
        and typ.strip() in TYPE_VALUES
        and sf.strip() in SNOWFLAKE_VALUES
        and odt.strip() in ODATA_TYPE_VALUES
        and nu.strip() in NULLABLE_VALUES
    )


def parse_rows(body_lines: list[str]) -> list[dict[str, str]]:
    """Parse the field rows that follow a column header for one table."""
    rows: list[dict[str, str]] = []
    i = 0
    n = len(body_lines)
    while i < n:
        window = body_lines[i: i + 6]
        if not is_row_start(window):
            # Continuation of previous description (or stray blank line).
            if rows and body_lines[i].strip():
                rows[-1]["description"] = (
                    rows[-1]["description"] + " " + body_lines[i].strip()
                ).strip()
            i += 1
            continue

        dc, od, typ, sf, odt, nu = (s.strip() for s in body_lines[i: i + 6])
        # Consume the description: everything up to the next row start.
        j = i + 6
        desc_parts: list[str] = []
        while j < n:
            if is_row_start(body_lines[j: j + 6]):
                break
            if body_lines[j].strip():
                desc_parts.append(body_lines[j].strip())
            j += 1
        rows.append({
            "dc": dc,
            "od": od,
            "type": typ,
            "snowflake": sf,
            "odata_type": odt,
            "nullable": nu,
            "description": " ".join(desc_parts).strip(),
        })
        i = j
    return rows


# ---------------------------------------------------------------------------
# Glossary parsing
# ---------------------------------------------------------------------------

GLOSSARY_TERMS = {
    "Machine", "Driver", "Organization", "Group/Fleet", "Depot",
    "Terminal", "Customer Depot", "Geofence", "RUC", "Off-road",
    "Running", "Stop", "Idling", "RULESET",
}


def parse_glossary(lines: list[str], start: int, end: int) -> list[tuple[str, str]]:
    """Return ``(term, definition)`` pairs from glossary lines.

    The glossary in the source occupies one line per cell: ``term`` then
    ``definition``, repeating. Blank lines are ignored.
    """
    pairs: list[tuple[str, str]] = []
    cells = [lines[i].strip() for i in range(start, end) if lines[i].strip()]
    i = 0
    while i < len(cells) - 1:
        term, defn = cells[i], cells[i + 1]
        if term in GLOSSARY_TERMS:
            pairs.append((term, re.sub(r"\s+", " ", defn).strip()))
            i += 2
        else:
            i += 1
    return pairs


# ---------------------------------------------------------------------------
# Markdown rendering helpers
# ---------------------------------------------------------------------------


def md_escape(text: str) -> str:
    """Escape characters that would break Markdown table cells.

    Empty cells are rendered as ``-`` to match the convention used by the
    source document.
    """
    text = text.replace("\\", "\\\\")
    text = text.replace("|", "\\|")
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text or "-"


def slug(name: str) -> str:
    return name.lower().replace("_", "-")


def render_table(name: str, friendly: str | None, description: str,
                 rows: list[dict[str, str]]) -> str:
    title = f"{name}" + (f" / {friendly}" if friendly else "")
    out: list[str] = [f"### {title}", ""]
    if description:
        out.extend([description.strip(), ""])
    out.extend([
        "| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |",
        "|---|---|---|---|---|---|---|---|",
    ])
    for idx, r in enumerate(rows, start=1):
        out.append(
            "| {n} | `{dc}` | `{od}` | {typ} | {sf} | {odt} | {nu} | {desc} |".format(
                n=idx,
                dc=r["dc"] or "-",
                od=r["od"] or "-",
                typ=md_escape(r["type"]),
                sf=md_escape(r["snowflake"]),
                odt=md_escape(r["odata_type"]),
                nu=md_escape(r["nullable"]),
                desc=md_escape(r["description"]),
            )
        )
    out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------


def extract_description(lines: list[str], start: int, header_index: int) -> str:
    """Return the prose between the table heading and its column header."""
    desc_lines: list[str] = []
    for idx in range(start + 1, header_index):
        text = lines[idx].strip()
        if text and text != "Description":
            desc_lines.append(text)
    return " ".join(desc_lines)


def slice_table(lines: list[str], start: int, next_start: int) -> tuple[str, list[str]]:
    """Return (description, body_lines) for a table between two start indices."""
    # Locate the column header line (Name (Data Connector)) within the slice.
    for idx in range(start, next_start):
        if lines[idx].strip() == COLUMN_HEADER:
            header_index = idx
            break
    else:
        return "", []
    description = extract_description(lines, start, header_index)
    # Skip the 7 header lines (Name (Data Connector) ... Description).
    body_start = header_index + 7
    return description, lines[body_start: next_start]


def find_section_end(lines: list[str], default: int) -> int:
    """Return the index of the line where field tables end.

    The source document includes a ``Change Requests`` section and a ``Notes``
    section after the last table. Both should be excluded from the parsed
    body so they aren't absorbed as the last field's description.
    """
    for i, line in enumerate(lines):
        if line.strip() in ("Change Requests", "Notes"):
            return i
    return default


def build_markdown(source: Path) -> str:
    lines = load_lines(source)
    starts = find_table_starts(lines)
    end_of_tables = find_section_end(lines, len(lines))

    # Glossary — the blob immediately after the line "Glossary" and before
    # the first table heading (GENERAL).
    glossary_pairs: list[tuple[str, str]] = []
    try:
        gloss_idx = next(i for i, l in enumerate(lines) if l.strip() == "Glossary")
        first_table = starts[0][0] if starts else len(lines)
        glossary_pairs = parse_glossary(lines, gloss_idx + 1, first_table)
    except StopIteration:
        pass

    out: list[str] = []
    out.append("# EROAD Analyst Bundle — Data Dictionary")
    out.append("")
    out.append(
        "Generated from `EROAD Analyst Data Dictionary.txt` by "
        "`scripts/parse_dictionary.py`. Do not edit by hand — re-run the "
        "script to regenerate."
    )
    out.append("")

    # Table of contents
    out.append("## Contents")
    out.append("")
    out.append("- [Glossary](#glossary)")
    for _, name, friendly in starts:
        label = f"{name}" + (f" / {friendly}" if friendly else "")
        out.append(f"- [{label}](#{slug(name)})")
    out.append("")

    # Glossary
    out.append("## Glossary")
    out.append("")
    if glossary_pairs:
        out.append("| Term | Definition |")
        out.append("|---|---|")
        for term, defn in glossary_pairs:
            out.append(f"| **{term}** | {md_escape(defn)} |")
    out.append("")

    # Tables
    out.append("## Field Descriptions")
    out.append("")
    for k, (start, name, friendly) in enumerate(starts):
        next_start = starts[k + 1][0] if k + 1 < len(starts) else end_of_tables
        description, body = slice_table(lines, start, next_start)
        rows = parse_rows(body)
        # Add a per-table anchor matching the TOC slug.
        out.append(f'<a id="{slug(name)}"></a>')
        out.append(render_table(name, friendly, description, rows))

    return "\n".join(out).rstrip() + "\n"


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    src = Path(argv[1]) if len(argv) > 1 else repo_root / "EROAD Analyst Data Dictionary.txt"
    dst = Path(argv[2]) if len(argv) > 2 else repo_root / "DATA_DICTIONARY.md"
    markdown = build_markdown(src)
    dst.write_text(markdown, encoding="utf-8")
    print(f"Wrote {dst} ({len(markdown):,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
