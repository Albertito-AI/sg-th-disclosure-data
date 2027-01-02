"""Trace one recorded observation, optionally with its recorded predecessor."""
import argparse
import csv
import hashlib
from html import escape
import json
import sys

from atlas_assist.domain import EVIDENCE, PANEL, PROMPTS
from validate import require, validate


EDITION = "0.1.0"
# Parsed data from d745e6059024580fb190e9d0f3020787f961388c. See TRACE.md.
PANEL_SHA256 = "e8d6f3f0408d7c612e410b5db8322656c87160ea98dde9532159dd8de06e0d58"
NOTICE = (
    "Independent human review pending. The records cover only financial years 2023 and 2025. "
    "No intervening year, current legal position, issuer compliance or enforcement outcome is inferred."
)
LABELS = {
    "listing_rule": "Listing rule",
    "practice_note": "Practice note",
    "prescribed_form": "Prescribed form",
    "regulator_announcement": "Regulator announcement",
}


def checked_panel():
    """Join only this edition, after checking all recorded roles and exact pinpoints."""
    observations, sources, evidence = validate()
    require(set(observations) == set(PANEL), "Observation IDs differ from the edition index")
    for key, (wording, change, first, last) in PANEL.items():
        row = observations[key]
        require((row["wording_class"], row["change_class"]) == (wording, change),
                f"{key}: check the recorded wording and change classes")
        for line in range(first, last + 1):
            require(len(evidence) >= line - 1, f"{key}: missing evidence record {line}")
            item = evidence[line - 2]
            actual = (item["observation_id"], item["source_id"], item["role"], item["pinpoint"])
            require(actual == (key, *EVIDENCE[line - 2]),
                    f"Evidence record {line}: check observation, source, role and exact pinpoint")
    require(len(evidence) == len(EVIDENCE), "Unexpected evidence record")
    encoded = json.dumps([observations, sources, evidence], sort_keys=True,
                         ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    require(hashlib.sha256(encoded).hexdigest() == PANEL_SHA256,
            f"Data differ from edition {EDITION}. Check the recorded text and source versions.")
    return observations, sources, evidence


def trace(observation_id, compare=False):
    """Trace each clause separately, including qualifications and applicability evidence."""
    require(observation_id in PANEL, "Use an exact observation ID from 2023 or 2025.")
    observations, sources, evidence = checked_panel()
    selected = observations[observation_id]
    ids = [observation_id]
    if compare:
        require(selected["compared_with"], "The baseline has no recorded predecessor. Select a 2025 observation.")
        ids.insert(0, selected["compared_with"])
    records = []
    for key in ids:
        row = observations[key]
        links = [
            {"evidence_record": number, "role": item["role"], "pinpoint": item["pinpoint"],
             "source": sources[item["source_id"]]}
            for number, item in enumerate(evidence, 2) if item["observation_id"] == key
        ]
        records.append({"observation": row, "clauses": links, "reading_question": PROMPTS[row["wording_class"]]})
    result = {"edition": EDITION, "panel_sha256": PANEL_SHA256, "scope": NOTICE, "records": records}
    if compare:
        before = records[0]["observation"]
        result["comparison"] = {
            "earlier_id": ids[0], "later_id": ids[1],
            "changed_coding_fields": [field for field in ("wording_class", "disclosure", "qualification")
                                      if before[field] != selected[field]],
            "recorded_change": selected["change_class"], "change_note": selected["change_note"],
        }
    return result


def lines(result):
    """Render the same fields in plain text for a terminal or screen reader."""
    yield f"Edition {result['edition']} | {result['scope']}"
    yield f"Panel SHA-256 {result['panel_sha256']}"
    if "comparison" in result:
        info = result["comparison"]
        changed = ", ".join(info["changed_coding_fields"]) or "none"
        yield f"\n{info['earlier_id']} to {info['later_id']} | {info['recorded_change']}"
        yield info["change_note"]
        yield f"Coding fields with different text: {changed}"
    for record in result["records"]:
        row = record["observation"]
        yield f"\n{row['observation_id']} | {row['wording_class']} | review {row['human_review']}"
        yield row["disclosure"]
        yield row["qualification"]
        yield record["reading_question"]
        for item in record["clauses"]:
            source = item["source"]
            yield (f"  evidence.csv #{item['evidence_record']} | {item['role']} | "
                   f"{LABELS[source['document_type']]} | {source['source_id']}")
            yield f"    {source['title']} ({source['language']})"
            yield f"    {source['version_scope']}"
            yield f"    {item['pinpoint']}"
            yield f"    {source['url']} (accessed {source['accessed']})"


def html_report(result):
    """Create a self-contained reading sheet with explicitly activated source links."""
    parts = ['''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';base-uri 'none'">
<title>Disclosure evidence | RegNav</title>
<style>body{margin:2rem auto;max-width:78rem;padding:0 1rem;color:#132d44;font:1rem/1.55 system-ui;overflow-wrap:anywhere}
h1,h2{font-family:Georgia,serif;line-height:1.2}h2{margin-top:0}section{border-top:4px solid #0c675d;padding-top:1rem}
main{display:grid;gap:2rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,28rem),1fr))}
li{border-top:1px solid #b0bdbf;padding:.8rem 0;break-inside:avoid}ol{padding-left:1.5rem}
a{color:#005e59}a:focus-visible{outline:3px solid #b94809;outline-offset:3px}
aside{border-left:4px solid #b94809;padding:.7rem 1rem;background:#fff6e9;margin-bottom:1.3rem}
footer{border-top:1px solid #b0bdbf;margin-top:1rem;padding-top:.7rem;font-size:.88rem}
@media print{body{font-size:10pt}a::after{content:" " attr(href);font-size:.88em}h2,h3{break-after:avoid}}
</style></head><body><header><h1>Disclosure evidence</h1>''']
    e = escape
    parts.append(f'<aside>Edition {e(result["edition"])}. {e(result["scope"])}</aside>')
    if "comparison" in result:
        c = result["comparison"]
        changed = ", ".join(c["changed_coding_fields"]) or "none"
        parts.append(f'<h2>{e(c["earlier_id"])} to {e(c["later_id"])}</h2>'
                     f'<p>{e(c["change_note"])}</p><p>Recorded classification <code>{e(c["recorded_change"])}</code>. '
                     f'Coding fields with different text: {e(changed)}.</p>')
    parts.append('</header><main>')
    for record in result["records"]:
        row = record["observation"]
        parts.append(f'<section><h2>{e(row["observation_id"])}</h2>'
                     f'<p>{e(row["wording_class"])} · review {e(row["human_review"])}</p>'
                     f'<h3>Disclosure</h3><p>{e(row["disclosure"])}</p>'
                     f'<h3>Qualification</h3><p>{e(row["qualification"])}</p>'
                     f'<aside>{e(record["reading_question"])}</aside><h3>Evidence in the register</h3><ol>')
        for item in record["clauses"]:
            s = item["source"]
            parts.append(f'<li><strong>{e(item["role"]).capitalize()} · {e(LABELS[s["document_type"]])}</strong>'
                         f'<p>{e(item["pinpoint"])}</p>'
                         f'<a rel="noreferrer" href="{e(s["url"])}">{e(s["title"])}</a> ({e(s["language"])})'
                         f'<p>{e(s["version_scope"])}</p><small>{e(s["source_id"])} · '
                         f'evidence.csv #{item["evidence_record"]} · accessed {e(s["accessed"])}</small></li>')
        parts.append('</ol></section>')
    parts.append(f'</main><footer>Panel SHA-256 <code>{e(result["panel_sha256"])}</code></footer></body></html>')
    return "\n".join(parts)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observation_id", choices=sorted(PANEL))
    parser.add_argument("--compare", action="store_true", help="Include the recorded 2023 predecessor for a 2025 observation.")
    parser.add_argument("--format", choices=("text", "json", "html"), default="text")
    args = parser.parse_args(argv)
    try:
        result = trace(args.observation_id, args.compare)
    except (ValueError, OSError, csv.Error) as error:
        print(f"Trace unavailable: {error}", file=sys.stderr)
        return 1
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.format == "html":
        print(html_report(result))
    else:
        print("\n".join(lines(result)))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
