# Historical catalogue data

[Reader’s guide](../THEOREM_INDEX.md) · [All entries](catalogue/README.md) · [Graph](../figures/proof-dependency-graph/README.md)

This edition covers 483 numbered records and 54 selected supplements. Each entry describes an argument, result, obstruction or question in its historical setting. The graph represents uses identified in those records. It does not certify the articles in this edition.

## Files

| File | Contents |
| --- | --- |
| [theorem-index.csv](theorem-index.csv) | One row per entry, in identifier order for the L series followed by the companion entries. |
| [research-dependencies.json](research-dependencies.json) | The same records with all field types, classification dictionaries, counts, CSV fingerprints, 1198 directed edges and one topological order. |
| [historical-locators.csv](historical-locators.csv) | 3496 references to 1692 distinct historical source files, including ledger lines and available decision records. |
| [check_catalogue.py](check_catalogue.py) | A standalone consistency check for this edition. |
| [evidence-register.md](evidence-register.md) | Lists of conditional claims, open questions, corrections and other qualifications with direct links to the records. |
| [catalogue](catalogue/README.md) | A directory and 28 topical pages rendering the entries with links in both directions. |

All text uses UTF-8. CSV files have one header row, comma delimiters, double-quote escaping and LF line endings. To read a list-valued CSV field, parse the CSV cell first and then decode its contents as a JSON array. The integer `ledger_line` uses zero for a supplement. Empty strings mean that the corresponding field does not apply or no separate item was identified. Use exact strings for record identifiers, including the leading zero in `L-01`.

## Record fields

| Fields | Interpretation |
| --- | --- |
| `id`, `title`, `round`, `record_type` | Identifier and descriptive metadata. The two types are `numbered` and `supplement`. R010 and its additional register share a stage. |
| `classes`, `evidence` | Lists of overlapping [classification and evidence labels](../THEOREM_INDEX.md#classification). |
| `statement`, `assumptions`, `boundary` | The historical claim, its domain and its principal limitation. These fields are intended to be read together. |
| `proof`, `review`, `correction`, `next` | Method, scope of the recorded review, any repair or refuted strengthening, and a subsequent use or remaining question. |
| `depends`, `used_by` | Directly identified prerequisites and their reverse references. Consult `scope` on the corresponding edge when a narrower use is specified. |
| `related` | Nonlogical cross-references, which may include comparisons, alternatives and corrections. They need not be symmetric. |
| `inputs`, `external` | Other ingredients, followed separately by references to methods, outside statements and comparisons. The precise role of each appears in the entry. A literature comparison need not be a proof input. |
| `sources` | Historical identifiers with optional section, equation or line descriptions after `#`. The order is preserved in the locator table. |
| `ledger`, `ledger_line`, `ledger_line_sha256` | Historical register identifier, one-based row in that text and SHA-256 of the decoded line encoded as UTF-8 without its terminator. |
| `decision` | Historical decision or status register where available. The controlling scope can also depend on a later correction identified under `sources`. |
| `page` | A link target relative to the root of this edition, including a heading fragment. |

The JSON object has `schema_version` 1. The lists `csv_fields` and `array_fields` specify the CSV layout. `proof_edges` has one object per pair of identifiers. In an object with `prerequisite` u and `dependent` v, at least one argument in v draws on u. The optional explanation in `scope` qualifies the use. Independent alternatives can both appear. An empty list of predecessors means that the catalogue identifies no prerequisite entry. A proof may still rely on the external or other inputs listed separately.

## Source boundary and fingerprints

The historical baseline identifier is `53ef52b9d3ba44bf6d8c559e8d69cf271972ba08`. It identifies the research snapshot used in preparing this edition. The source identifiers are archival names. They are neither links into this distribution nor a claim that the underlying drafts are publicly available.

The locator table has one row per `id`, `kind` and `ordinal`. The kinds `ledger` and `decision` use ordinal zero. For `source` the ordinal is the one-based position in `sources`. The pair `historical_identifier`, `pin` separates the filename from its locator. `file_sha256` and `byte_count` refer to the bytes read in the historical working copy. `line_count` counts lines after decoding as UTF-8 with any initial byte order mark removed. The last field repeats the line fingerprint only for ledger rows.

Line-ending normalization, changes to trailing spaces or a subsequent revision can change a file fingerprint. In particular an earlier review can describe a different byte sequence. The local scope recorded in `review` governs the interpretation. Inclusion of an identifier here does not extend an old review to every later edit.

## Reproducing the checks

Run the following from the edition root with Python 3.10 or later. It uses the standard library, reads local files and writes no output files.

```sh
python -B -X utf8 data/check_catalogue.py
```

The check compares CSV values with JSON, verifies the complete numbered sequence and all locator associations, and checks the directed edges, reverse references, topological order, links, rendered entries and graph files. CSV fingerprints use LF after decoding, so a checkout with CRLF can still be verified. The program checks the consistency of the historical metadata included here. Recomputing a historical file fingerprint or deciding whether a proof is valid requires the corresponding source material.

To find all uses of one result, including restricted imports, the following example uses only the JSON file.

```python
from pathlib import Path
import json

data = json.loads(Path("data/research-dependencies.json").read_text(encoding="utf-8"))
for edge in data["proof_edges"]:
    if edge["prerequisite"] == "L-241":
        print(edge["dependent"], edge["scope"])
```
