"""Validate the historical panel and optionally print a comparison. Python 3 only."""
import argparse
import csv
import sys
from datetime import date
from itertools import product
from pathlib import Path
from urllib.parse import urlsplit

DATA = Path(__file__).resolve().parent / "data"

COLUMNS = {
    "observations": "observation_id year jurisdiction topic wording_class disclosure qualification compared_with change_class change_note human_review",
    "sources": "source_id jurisdiction document_type title language version_scope url accessed",
    "evidence": "observation_id source_id role pinpoint",
}
WORDING = {
    "rule_with_exclusion_and_guidance", "recommendation",
    "conditional_direction", "direction_and_recommendation",
}
CHANGES = {"same_reading", "renumbered_same_reading", "changed_reading"}
TOPICS = ("targets", "stakeholders")
YEARS = ("2023", "2025")
COUNTRIES = ("SG", "TH")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_table(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        require(reader.fieldnames == COLUMNS[name].split(), f"{name}: unexpected columns")
        rows = list(reader)
    for line, row in enumerate(rows, start=2):
        require(None not in row, f"{name}:{line}: extra column")
        for key, value in row.items():
            if key == "compared_with" and value == "":
                continue
            require(value is not None and value.strip(), f"{name}:{line}: empty {key}")
    return rows


def index_by(rows, key):
    indexed = {row[key]: row for row in rows}
    require(len(indexed) == len(rows), f"Duplicate {key}")
    return indexed


def validate():
    observations = index_by(load_table("observations"), "observation_id")
    sources = index_by(load_table("sources"), "source_id")
    evidence = load_table("evidence")
    expected_ids = {f"{country.lower()}-{topic}-{year}"
                    for country, topic, year in product(COUNTRIES, TOPICS, YEARS)}
    require(set(observations) == expected_ids, "Missing or unexpected observations")

    for obs_id, row in observations.items():
        country, topic, year = obs_id.split("-")
        require((row["jurisdiction"], row["topic"], row["year"]) == (country.upper(), topic, year),
                f"{obs_id}: ID disagrees with observation fields")
        require(row["wording_class"] in WORDING, f"{obs_id}: unknown wording class")
        require(row["human_review"] == "pending", f"{obs_id}: review declaration requires evidence and a revised edition")
        if year == YEARS[0]:
            require(row["change_class"] == "baseline" and row["compared_with"] == "",
                    f"{obs_id}: invalid baseline")
        else:
            require(row["change_class"] in CHANGES and row["compared_with"] == f"{country}-{topic}-{YEARS[0]}",
                    f"{obs_id}: invalid earlier comparison")

    for src_id, row in sources.items():
        parsed = urlsplit(row["url"])
        require(parsed.scheme == "https" and parsed.hostname, f"{src_id}: invalid HTTPS URL")
        date.fromisoformat(row["accessed"])

    seen_links = set()
    linked_sources = set()
    supported = set()
    for link in evidence:
        obs_id, src_id = link["observation_id"], link["source_id"]
        require(obs_id in observations and src_id in sources, f"Unresolved evidence link: {obs_id}, {src_id}")
        require(observations[obs_id]["jurisdiction"] == sources[src_id]["jurisdiction"],
                f"{obs_id}: source jurisdiction mismatch")
        require(link["role"] in {"instruction", "qualification", "applicability"}, f"{obs_id}: unknown role")
        key = tuple(link.values())
        require(key not in seen_links, f"Duplicate evidence link: {key}")
        seen_links.add(key)
        linked_sources.add(src_id)
        if link["role"] == "instruction":
            supported.add(obs_id)
    require(supported == set(observations), "An observation lacks a source for its instruction")
    require(linked_sources == set(sources), "A source lacks an evidence link")
    return observations, sources, evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", choices=TOPICS, help="print each jurisdiction's observations by year")
    args = parser.parse_args()
    try:
        observations, sources, evidence = validate()
    except (ValueError, OSError, csv.Error) as error:
        sys.exit(f"Validation failed: {error}")
    print(f"Validated {len(observations)} observations, {len(sources)} source records and {len(evidence)} evidence links.")
    if args.compare:
        for country, year in product(COUNTRIES, YEARS):
            row = observations[f"{country.lower()}-{args.compare}-{year}"]
            print(f"\n{country} {year} [{row['change_class']}]")
            print(row["disclosure"], row["qualification"])
            if row["compared_with"]:
                print(row["change_note"])


if __name__ == "__main__":
    main()
