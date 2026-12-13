"""Cross-check a proposed reading against edition 0.1.0 of the historical panel."""

DESCRIPTION = (
    "Compare a proposed disclosure coding and its source IDs with one 2023 or 2025 "
    "observation. Return clause references, missing editions and issues for human review."
)
# The immutable edition is small enough to address exact evidence rows offline.
# Each tuple records wording class, change class and inclusive data/evidence.csv
# line numbers (line 1 is the header). The tests check the projection against the CSVs.
PANEL = {
    "sg-targets-2023": ("rule_with_exclusion_and_guidance", "baseline", 2, 4),
    "sg-stakeholders-2023": ("recommendation", "baseline", 5, 5),
    "th-targets-2023": ("conditional_direction", "baseline", 6, 6),
    "th-stakeholders-2023": ("direction_and_recommendation", "baseline", 7, 8),
    "sg-targets-2025": ("rule_with_exclusion_and_guidance", "same_reading", 9, 13),
    "sg-stakeholders-2025": ("recommendation", "renumbered_same_reading", 14, 15),
    "th-targets-2025": ("conditional_direction", "same_reading", 16, 18),
    "th-stakeholders-2025": ("direction_and_recommendation", "same_reading", 19, 22),
}
PROMPTS = {
    "rule_with_exclusion_and_guidance": "Separate the rule, the exclusion procedure and the guide. Check climate separately.",
    "recommendation": "Check the paragraph number for this year and retain the materiality qualification.",
    "conditional_direction": "Check the condition in the Thai text before describing the duty.",
    "direction_and_recommendation": "Compare the verbs for identifying groups and explaining the response.",
}
EVIDENCE = [
    ('sg-rule-2023', 'instruction', 'Rule 711B(1)(c)'),
    ('sg-rule-2023', 'qualification', 'Rule 711B(2), first sentence; read second sentence for separate climate treatment'),
    ('sg-guide-2023', 'instruction', 'Paragraph 4.1(d), first sentence'),
    ('sg-guide-2023', 'instruction', 'Paragraph 3.6, second paragraph, final sentence'),
    ('th-form-2023', 'instruction', 'Part 1, section 3.1, printed p. 11, second paragraph (organisational goals)'),
    ('th-form-2023', 'instruction', 'Part 1, section 3.2.2, printed p. 11, instruction on stakeholder groups and expectations'),
    ('th-form-2023', 'qualification', 'Part 1, section 3.2.2, printed p. 11, final clause on the company’s response'),
    ('sg-rule-2025', 'instruction', 'Rule 711B(1)(c)'),
    ('sg-rule-2025', 'qualification', 'Rule 711B(2), first sentence; read second sentence for separate climate treatment'),
    ('sg-guide-2025-jan', 'instruction', 'Paragraph 4.1(d), first sentence'),
    ('sg-guide-2025-aug', 'instruction', 'Paragraph 4.1(d), first sentence'),
    ('sg-transition', 'applicability', 'p. 2, FY2025 and FY2026 rows and footnote 2(c)'),
    ('sg-guide-2025-jan', 'instruction', 'Paragraph 3.5, second paragraph, final sentence'),
    ('sg-guide-2025-aug', 'instruction', 'Paragraph 3.5, second paragraph, final sentence'),
    ('th-form-2023', 'instruction', 'Part 1, section 3.1, printed p. 11, second paragraph (organisational goals)'),
    ('th-successor', 'applicability', 'Cover, financial year from which the successor form applies'),
    ('th-transition', 'applicability', 'Second paragraph and notes (1), effective date of Tor Jor. 48/2568'),
    ('th-form-2023', 'instruction', 'Part 1, section 3.2.2, printed p. 11, instruction on stakeholder groups and expectations'),
    ('th-form-2023', 'qualification', 'Part 1, section 3.2.2, printed p. 11, final clause on the company’s response'),
    ('th-successor', 'applicability', 'Cover, financial year from which the successor form applies'),
    ('th-transition', 'applicability', 'Second paragraph and notes (1), effective date of Tor Jor. 48/2568'),
]
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "observation_id": {"type": "string", "enum": list(PANEL)},
        "wording_class": {"type": "string", "enum": list(PROMPTS)},
        "change_class": {"type": "string", "enum": [
            "baseline", "same_reading", "renumbered_same_reading", "changed_reading"]},
        "source_ids": {"type": "array", "maxItems": 20,
                       "items": {"type": "string", "minLength": 1, "maxLength": 80}},
    },
    "required": ["observation_id", "wording_class", "change_class", "source_ids"],
}
EXAMPLE = {
    "observation_id": "sg-stakeholders-2025", "wording_class": "recommendation",
    "change_class": "changed_reading", "source_ids": ["sg-guide-2025-aug"],
}


def analyse(data: dict) -> dict:
    observation = data["observation_id"]
    wording, change, start, end = PANEL[observation]
    trace = [
        {"source_id": source, "role": role, "pinpoint": pinpoint, "line": line}
        for line, (source, role, pinpoint) in enumerate(EVIDENCE[start-2:end-1], start)
    ]
    proposed = set(data["source_ids"])
    expected = {row["source_id"] for row in trace}
    coding = {"wording_class": wording, "change_class": change}
    return {
        "observation_id": observation, "edition": "0.1.0", "panel": coding,
        "differences": [key for key in coding if data[key] != coding[key]],
        "missing_source_ids": sorted(expected - proposed),
        "outside_observation": sorted(proposed - expected),
        "evidence_file": "data/evidence.csv", "trace": trace,
        "next_check": PROMPTS[wording],
        "scope": "Independent human review pending. Check the originals in data/sources.csv. "
                 "Agreement tracks this edition only and says nothing about issuer compliance.",
    }
