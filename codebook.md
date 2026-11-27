# Coding the two reporting years

This dataset asks two questions of each jurisdiction. What information about general sustainability targets does the issuer report, and how does the reporting instrument qualify that instruction? What stakeholder information does the instrument call for, and how is its scope defined?

Each observation covers a single topic, jurisdiction and calendar financial year ending on 31 December. Singapore observations concern SGX Mainboard issuers. Thai observations concern the standard annual Form 56-1 One Report. The passages address disclosure. Assessing an actual issuer’s compliance or a legal remedy requires additional facts and authority.

## Read or join the tables

| File | Unit | How to use it |
| --- | --- | --- |
| [observations.csv](data/observations.csv) | One jurisdiction, topic and year | Filter by topic or year. Use the observation ID to cite a reading. |
| [evidence.csv](data/evidence.csv) | An observation’s connection to a particular source and pinpoint | Join on `observation_id`, then use `source_id` to retrieve the instrument. Each pinpoint explains where to check the reading. |
| [sources.csv](data/sources.csv) | One version of one source | Use the recorded version and source language when checking a clause. The access date records when the document was consulted. |

The files use UTF-8, a header row and comma-separated fields. A passage can appear against both years or support several observations. Two editions of the same instrument have separate source IDs. Counting evidence rows would therefore give a different quantity from counting reporting instructions.

## Observation fields

| Field | Meaning |
| --- | --- |
| `observation_id` | Stable combination of lower-case jurisdiction, topic and year, such as `sg-stakeholders-2025`. |
| `year`, `jurisdiction`, `topic` | Calendar financial year, Singapore (`SG`) or Thailand (`TH`), and either `targets` or `stakeholders`. |
| `wording_class` | The combination of textual instructions specified below. |
| `disclosure`, `qualification` | English paraphrases of what is requested and the condition, limit or response language that bears on it. |
| `compared_with` | The earlier observation ID in the same jurisdiction and topic. Empty for the 2023 baseline. |
| `change_class`, `change_note` | Classification and reason for the comparison with the earlier observation. |
| `human_review` | `pending` means independent human assessment of the legal reading is outstanding. |

## Distinguish the operative wording

* **rule_with_exclusion_and_guidance** records a component in an exchange rule, the issuer's obligation to account for an exclusion, and related guidance describing how to report.
* **recommendation** records a guide asking the issuer to disclose specified information using “should”.
* **conditional_direction** records an instruction that applies when the stated condition is met. Thai section 3.1 attaches *ถ้ามี* (“if any”) to the organisation's sustainability goals.
* **direction_and_recommendation** records two clauses with different effects. Thai section 3.2.2 directs the company to identify relevant stakeholder groups and summarise expectations, then uses *ควร* (“should”) for describing its response.

In the evidence table, `instruction` identifies the origin of the reporting instruction, `qualification` identifies an exception, limit or qualified additional instruction, and `applicability` identifies material bearing on the edition that applies. A single instruction can contain its own condition. Read the pinpoint and both observation text fields together.

## Compare years

`baseline` identifies the initial observation. `same_reading` records continuity in the particular instruction and qualification being compared. `renumbered_same_reading` means the relevant paragraph number moved while the coded reading remained the same. Reserve `changed_reading` for a substantive difference in the coded object, instruction or qualification. A change elsewhere in the instrument can be important even where these two topics have the same reading. The two observed years do not establish what happened in every intervening year.

For Singapore, select by reporting year. SGX’s implementation table distinguishes the FY2025 report published in 2026 from the FY2026 report published in 2027. The archive contains two 2025 editions of Practice Note 7.6. Consult both editions for paragraphs 3.5 and 4.1(d). In Thailand, check the original Thai form’s cover and the starting financial year on the successor form. The English in the observations is a working translation.

Run the structural checks and print one comparison with the Python standard library:

```sh
python3 validate.py
python3 validate.py --compare stakeholders
```

To repeat the reading, start with the instrument and date in the source register. Write down the actor, object of disclosure, operative verb, condition and pinpoint before looking at the observation. When readings differ, record the competing translation or clause, and identify which difference would change the classification.
