# EDC-Dictionary

Repository holding the **EROAD Analyst Bundle Data Dictionary** — the schema
reference for the Enterprise Data Connector (EDC, Snowflake share) and the
OData API (Marketplace app).

## Contents

| File | What it is |
|---|---|
| [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md) | **Browse this** — a clean, indexed Markdown rendering of every table, with one Markdown table per entity (glossary, 25 dimensions/facts, ~315 fields). |
| [`EROAD Analyst Data Dictionary.txt`](EROAD%20Analyst%20Data%20Dictionary.txt) | Raw text export from the source Word document. Treated as the source of truth — keep in sync when the upstream dictionary changes. |
| [`EROAD Analyst Data Dictionary.docx`](EROAD%20Analyst%20Data%20Dictionary.docx) | Original Word document (formatted, with author comments). |
| [`scripts/parse_dictionary.py`](scripts/parse_dictionary.py) | Regenerates `DATA_DICTIONARY.md` from the `.txt` export. |
| [`LICENSE`](LICENSE) | MIT. |

## Tables at a glance

**Dimensions** — descriptions of entities:
`DIM_DRIVER`, `DIM_GROUP`, `DIM_GROUP_HAS_DRIVERS`, `DIM_GROUP_HAS_MACHINES`,
`DIM_MACHINE`, `DIM_MACHINE_ACTIVATIONS`, `DIM_ORGANISATION`, `DIM_GEOFENCE`.

**Facts** — events and measurements:
`FACT_GEOFENCE_VISIT`, `FACT_DAILY_MACHINE_REPORT`, `FACT_MACHINE_EVENT`,
`FACT_MACHINE_MOVEMENT`, `FACT_LOGBOOK_VIOLATION`, `FACT_ELD_VIOLATION`,
`FACT_OVERSPEED_SESSION`, `FACT_HARSH_DRIVING_EVENT`, `FACT_FUEL_TRANSACTION`,
`FACT_MACHINE_SERVICE`, `FACT_DRIVER_INSPECTION`, `FACT_DEFECT_LOG`,
`FACT_DRIVER_LOG`, `FACT_ELD_DRIVER_LOG`, `FACT_VEHICLE_TRIP`,
`FACT_DIGITAL_INPUT_EVENT`.

Every row in `DATA_DICTIONARY.md` shows the Data Connector (Snowflake) name,
the OData API name, the data type as published by each surface, the Snowflake
type, the OData type, nullability, and the field description.

## Updating the dictionary

When the upstream dictionary (`.docx`) changes:

1. Re-export the Word document as plain text and overwrite
   `EROAD Analyst Data Dictionary.txt`. Keep the file name and encoding
   (UTF-8 with carriage-return cell separators — Word's default plain-text
   export already produces this).
2. Regenerate the Markdown:

   ```sh
   python3 scripts/parse_dictionary.py
   ```

   No external dependencies are required (standard library only, Python 3.9+).
3. Commit `EROAD Analyst Data Dictionary.txt`, the updated `.docx`, and the
   regenerated `DATA_DICTIONARY.md` together.

The parser is tolerant of: missing OData names, missing nullability cells,
multi-line descriptions (including embedded JSON examples), and the U+FFFD
"soft separator" characters left over from the Word export.

## License

[MIT](LICENSE).
