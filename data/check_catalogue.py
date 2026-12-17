"""Check the historical result catalogue offline. Requires Python 3.10 or later."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import csv
import hashlib
import html
import json
import re
import sys
from urllib.parse import unquote
import xml.etree.ElementTree as ET


DATA = Path(__file__).resolve().parent
ROOT = DATA.parent
FIG = ROOT / "figures" / "proof-dependency-graph"
HEX = re.compile(r"[0-9a-f]{64}")
FIELDS = (
    "id title round record_type classes evidence statement assumptions boundary proof review "
    "correction next depends used_by related inputs external sources ledger ledger_line "
    "ledger_line_sha256 decision page"
).split()
ARRAYS = "classes evidence sources depends external related inputs used_by".split()
LOC_FIELDS = (
    "id kind ordinal historical_identifier pin file_sha256 byte_count line_count ledger_line_sha256"
).split()


def check(test, note):
    if not test:
        raise ValueError(note)


def read(path):
    return path.read_text(encoding="utf-8")


def rows(name, fields, hashes):
    path = DATA / name
    digest = hashlib.sha256(read(path).encode("utf-8")).hexdigest()
    check(digest == hashes[name], f"CSV digest mismatch in {name}")
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        check(reader.fieldnames == fields, f"Header mismatch in {name}")
        result = list(reader)
    for i, row in enumerate(result, 2):
        check(None not in row and all(v is not None for v in row.values()), f"Invalid {name} row {i}")
    return result


def validate_records(graph):
    check(graph["schema_version"] == 1 and graph["edition"] == "R020", "Unexpected edition")
    check(re.fullmatch("[0-9a-f]{40}", graph["baseline"]), "Missing baseline identifier")
    check(set(graph["classes"]) == set("ABCDEFGHIJ"), "Class key is incomplete")
    check(graph["csv_fields"] == FIELDS and graph["array_fields"] == ARRAYS, "Incorrect field map")
    table = rows("theorem-index.csv", FIELDS, graph["csv_lf_sha256"])
    by_id = {}
    for row in table:
        k = row["id"]
        check(k not in by_id, f"Duplicate record {k}")
        for key in ARRAYS:
            values = json.loads(row[key])
            check(isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values),
                  f"{k} invalid list in {key}")
            check(len(set(values)) == len(values), f"{k} duplicate value in {key}")
            row[key] = values
        row["ledger_line"] = int(row["ledger_line"])
        for key in ("title", "statement", "assumptions", "boundary", "proof", "review", "next", "sources"):
            check(row[key], f"{k} missing {key}")
        for key in ("classes", "evidence"):
            check(row[key] and set(row[key]) <= set(graph[key]), f"{k} unrecognized {key}")
        check(re.fullmatch(r"R0(?:0\d|1\d)", row["round"]), f"{k} invalid stage")
        if row["record_type"] == "numbered":
            check(row["ledger"] and row["ledger_line"] > 0 and row["decision"]
                  and HEX.fullmatch(row["ledger_line_sha256"]), f"{k} invalid ledger fields")
        else:
            check(row["record_type"] == "supplement" and k.startswith(row["round"] + "."),
                  f"{k} invalid supplement")
            check(not row["ledger"] and not row["ledger_line_sha256"] and row["ledger_line"] == 0,
                  f"{k} spurious ledger entry")
        for flag, evidence in [("G", "finite"), ("I", "open")]:
            if flag in row["classes"]:
                check(evidence in row["evidence"], f"{k} missing {evidence} label")
        if "J" in row["classes"]:
            check(row["correction"], f"{k} missing correction or counterexample")
        if "F" in row["classes"]:
            check(row["inputs"] or row["external"], f"{k} unspecified conditional input")
        by_id[k] = row
    numbered = [x["id"] for x in table if x["record_type"] == "numbered"]
    check(numbered == [f"L-{n:02}" for n in range(1, 484)], "Numbered sequence differs from L-01 through L-483")
    check(table == graph["records"], "JSON records differ from decoded CSV records")
    return by_id


def validate_locators(graph, by_id):
    loc = rows("historical-locators.csv", LOC_FIELDS, graph["csv_lf_sha256"])
    expected = {}
    for k, row in by_id.items():
        if row["ledger"]:
            expected[k, "ledger", 0] = row["ledger"], "L" + str(row["ledger_line"]), row["ledger_line_sha256"]
        if row["decision"]:
            expected[k, "decision", 0] = row["decision"], "", ""
        for i, source in enumerate(row["sources"], 1):
            path, _, pin = source.partition("#")
            expected[k, "source", i] = path, pin, ""
    files = {}
    for row in loc:
        key = row["id"], row["kind"], int(row["ordinal"])
        name = row["historical_identifier"]
        check(key in expected, f"Duplicate or unexpected locator {key}")
        check(expected.pop(key) == (name, row["pin"], row["ledger_line_sha256"]),
              f"Locator disagrees with result {key}")
        check(name and not name.startswith("/") and "\\" not in name and ".." not in name.split("/")
              and ":" not in name, f"Identifier is not relative at {key}")
        digest, length, nlines = row["file_sha256"], int(row["byte_count"]), int(row["line_count"])
        check(HEX.fullmatch(digest) and min(length, nlines) > 0, f"Invalid file metadata at {key}")
        meta = digest, length, nlines
        check(files.setdefault(name, meta) == meta, f"Conflicting file metadata for {name}")
        for first, last in re.findall(r"\bL(\d+)(?:[–-](\d+))?", row["pin"]):
            check(0 < int(first) <= int(last or first) <= nlines, f"Line range out of bounds at {key}")
    check(not expected, f"Missing locators {list(expected)[:3]}")
    return len(loc), len(files)


def validate_edges(graph, by_id):
    edges = set()
    reverse = set()
    for k, row in by_id.items():
        for key in ("depends", "used_by", "related"):
            check(all(t in by_id and t != k for t in row[key]), f"{k} invalid {key} target")
        check(set(row["related"]).isdisjoint(row["depends"]), f"{k} duplicated comparison")
        edges.update((x, k) for x in row["depends"])
        reverse.update((k, x) for x in row["used_by"])
    pairs = [(e["prerequisite"], e["dependent"]) for e in graph["proof_edges"]]
    check(all(isinstance(e["scope"], str) for e in graph["proof_edges"]), "Invalid edge scope")
    check(len(pairs) == len(set(pairs)) and set(pairs) == reverse == edges,
          "Proof edges disagree with direct or reverse references")
    for item in graph["proof_edges"]:
        u, v = item["prerequisite"], item["dependent"]
        if "F" in by_id[u]["classes"] and "F" not in by_id[v]["classes"]:
            check(item["scope"].strip(), f"Unspecified use of a conditional record at {u} to {v}")
        if "H" in by_id[u]["classes"]:
            check("H" in by_id[v]["classes"], f"Unqualified use of a proposal at {u} to {v}")
    order = graph["topological_order"]
    position = {v: i for i, v in enumerate(order)}
    check(len(order) == len(position) and set(position) == set(by_id), "Incomplete topological order")
    for u, v in edges:
        check(position[u] < position[v], f"Order violation at {u} to {v}")
    return edges


def validate_summary(graph, by_id, edges, locators, files):
    types = Counter(row["record_type"] for row in by_id.values())
    counts = dict(numbered=types["numbered"], supplements=types["supplement"], records=len(by_id),
                  edges=len(edges), locators=locators, historical_files=files)
    for key in ("classes", "evidence"):
        actual = Counter(v for row in by_id.values() for v in row[key])
        counts[key] = {v: actual[v] for v in graph[key]}
    check(graph["summary"] == counts, "Summary differs from the actual inventory")


def md_anchor(text):
    return re.sub(r"[^\w -]", "", text.lower()).replace(" ", "-")


def unescape_md(text):
    return html.unescape(re.sub(r"\\([\\_*\[\]~`$|])", r"\1", text))


def validate_pages(by_id):
    directory = DATA / "catalogue"
    paths = [ROOT / "THEOREM_INDEX.md", DATA / "README.md", DATA / "evidence-register.md", FIG / "README.md"]
    paths.extend(directory.glob("*.md"))
    texts = {p: read(p) for p in paths}
    anchors = {p: {md_anchor(t) for t in re.findall(r"^#+ (.+)$", s, re.M)} for p, s in texts.items()}
    seen = set()
    destinations = {}
    listing = texts[directory / "README.md"]
    status = texts[DATA / "evidence-register.md"]
    for name, test in [
        ("Open questions", lambda x: "I" in x["classes"]),
        ("Exploratory records", lambda x: "H" in x["classes"]),
        ("Conditional components", lambda x: "F" in x["classes"]),
        ("Review limits", lambda x: "internal-review" not in x["evidence"]),
        ("Corrections", lambda x: "J" in x["classes"]),
        ("Finite evidence", lambda x: "G" in x["classes"]),
    ]:
        section = status.partition("## " + name + "\n")[2].partition("\n## ")[0]
        actual = re.findall(r"^\| \[([\w.-]+)\]\(", section, re.M)
        check(actual == [k for k, x in by_id.items() if test(x)], f"Invalid evidence register under {name}")
    for path, text in texts.items():
        for link in re.findall(r"(?<!\\)\]\(([^)\n]+)\)", text):
            name, _, fragment = link.partition("#")
            raw = (path.parent / unquote(name)) if name else path
            if raw not in destinations:
                target = raw.resolve()
                check(target.is_relative_to(ROOT) and target.is_file(), f"Broken link in {path.name} to {link}")
                destinations[raw] = target
            target = destinations[raw]
            if fragment:
                check(unquote(fragment) in anchors.get(target, set()), f"Invalid fragment in {path.name} to {link}")
        if path.parent != directory or path.name == "README.md":
            continue
        parts = re.split(r"^## ([\w.-]+)\n", text, flags=re.M)
        for k, section in zip(parts[1::2], parts[2::2]):
            check(k in by_id and k not in seen, f"Unexpected rendered entry {k}")
            seen.add(k)
            x = by_id[k]
            dest = path.name + "#" + md_anchor(k)
            check(x["page"] == "data/catalogue/" + dest and f"[{k}]({dest})" in listing, f"{k} missing in directory")
            section = unescape_md(section)
            for key in ("title", "statement", "assumptions", "boundary", "review", "proof", "correction", "next"):
                check(x[key] in section, f"{k} has different {key} text in its page")
            for key in ("sources", "inputs", "external"):
                check(all(s in section for s in x[key]), f"{k} missing {key} text in its page")
            for key in ("depends", "used_by", "related"):
                for other in x[key]:
                    destination = by_id[other]["page"].removeprefix("data/catalogue/")
                    check(f"[{other}]({destination})" in section, f"{k} missing link to {other}")
    check(seen == set(by_id), "Missing rendered records")
    return len(paths)


def validate_graph_files(graph, by_id, edges):
    dot = read(FIG / "historical-uses.dot")
    vertices = re.findall(r'^  "([^"]+)" \[label="[^"]+",.*URL="\.\./\.\./([^"]+)"\];', dot, re.M)
    check(len(vertices) == len(by_id) and dict(vertices) == {k: x["page"] for k, x in by_id.items()},
          "Graphviz vertices disagree with the data")
    links = re.findall(r'^  "([^"]+)" -> "([^"]+)"', dot, re.M)
    check(len(links) == len(edges) and set(links) == edges, "Graphviz edges disagree with the data")
    xml = ET.parse(FIG / "selected-paths.svg")
    marked = {n.attrib["data-record"] for n in xml.iter() if "data-record" in n.attrib}
    selected = {(n.attrib["data-from"], n.attrib["data-to"]) for n in xml.iter() if "data-from" in n.attrib}
    check(marked <= set(by_id) and selected and selected <= edges and
          {v for pair in selected for v in pair} == marked, "Static diagram has an unknown vertex or edge")
    explorer = read(FIG / "explorer.html")
    found = re.search(r'<script id="catalogue" type="application/json">(.*?)</script>', explorer, re.S)
    check(found, "Missing data in the explorer")
    obj = json.loads(found.group(1))
    check(obj["classes"] == graph["classes"] and obj["evidence"] == graph["evidence"], "Explorer labels differ")
    scopes = {e["prerequisite"] + "|" + e["dependent"]: e["scope"] for e in graph["proof_edges"] if e["scope"]}
    check(obj["scopes"] == scopes, "Explorer dependency scopes differ")
    check(set(obj["fields"]) == set(FIELDS) - {"ledger_line_sha256", "record_type"}, "Explorer fields differ")
    check(obj["records"] == [[x[k] for k in obj["fields"]] for x in by_id.values()], "Explorer records differ")


def main():
    graph = json.loads(read(DATA / "research-dependencies.json"))
    records = validate_records(graph)
    locator_count, file_count = validate_locators(graph, records)
    edges = validate_edges(graph, records)
    validate_summary(graph, records, edges, locator_count, file_count)
    path_count = validate_pages(records)
    validate_graph_files(graph, records, edges)
    print(f"PASS  {len(records)} records including L-01 through L-483")
    print(f"PASS  {locator_count} locators across {file_count} historical file identifiers")
    print(f"PASS  {len(edges)} directed uses, reverse references and topological order")
    print(f"PASS  {path_count} Markdown pages, diagram, Graphviz file and offline explorer data")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, csv.Error, ET.ParseError, TypeError) as err:
        sys.exit(f"FAIL  {err}")
