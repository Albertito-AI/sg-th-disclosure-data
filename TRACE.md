# Trace a disclosure observation to its edition and clause

A reader can follow one recorded observation or inspect two financial years
side by side. All three tables in [data](data) are read locally. No software
outside Python 3.8 or newer is needed. Start in the repository root.

```sh
python3 trace_observation.py sg-targets-2023
python3 trace_observation.py sg-stakeholders-2025 --compare
python3 trace_observation.py th-stakeholders-2025 --compare --format html > reading.html
python3 trace_observation.py th-targets-2025 --compare --format json
```

Choose a fresh output filename when redirecting. Open the saved HTML file
in a browser. It contains no external assets or scripts. The source links
use the URLs recorded in the register. Opening one requires a connection.
The page includes the reading, qualification, source language, edition
scope, recorded access date and each exact pinpoint. Printed pages include
the source addresses. For a plain-text reading, omit the format option.

## Four questions for a second reader

| Select a 2025 observation with `--compare` | What should be checked independently? |
| --- | --- |
| `sg-targets-2025` | Which entry is the listing rule and which is a practice note? Identify the qualification separately. |
| `sg-stakeholders-2025` | Compare the two guide editions in the later year. Which pinpoint moved relative to the earlier guide? |
| `th-targets-2025` | Which form supplies the instruction? What evidence concerns the applicability of a different edition? |
| `th-stakeholders-2025` | Inspect the original verbs separately for expectations and the company’s response. What would a competing translation change? |

The JSON result keeps every source with the clause it supports. Evidence
record numbers count the header as record one. The three comparison fields
are `wording_class`, `disclosure` and `qualification`. An empty list of text
differences covers only those fields. The comparison separately preserves
the recorded change class, change note, pinpoint and source version. It
does not assign legal rank or turn a transition announcement into a rule.

The baseline has no recorded predecessor. The program refuses to invent
one or supply an observation for an unrecorded year. All eight observations
await independent human legal review. This edition contains no sample of
company filings, enforcement outcomes or evidence for other years. Consult
the [codebook](codebook.md) before drawing any comparison.

## Check the trail

```sh
python3 validate.py
python3 -m unittest -v test_trace
```

The reader first runs the existing structural checks. It then compares the
edition-specific [index](atlas_assist/domain.py) with every evidence record
in order, including the role, source and full pinpoint. A SHA-256 check
covers the parsed panel at [the source revision](https://github.com/Albertito-AI/sg-th-disclosure-data/tree/d745e6059024580fb190e9d0f3020787f961388c/data).
The input is a JSON array of the observation index, source index and ordered
evidence rows returned by `validate()`, with sorted keys, compact separators,
unescaped Unicode and UTF-8 encoding. This avoids treating a change in CSV
line endings as a change to the reading.

The checks detect departure from the stored edition. They cannot authenticate
a publisher, verify translations or establish legal accuracy. A future edition
needs a new evidence review and matching index and digest. The original
historical tables and pending review declarations remain unchanged.
