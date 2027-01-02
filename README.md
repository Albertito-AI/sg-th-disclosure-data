# Sustainability disclosure in Singapore and Thailand

Which omission would matter if an issuer published its sustainability policy without giving a target? This dataset records what three kinds of instrument ask of a reader: a Singapore Exchange Mainboard listing rule, the accompanying reporting guide, and Thailand’s prescribed annual reporting form. It covers **two calendar financial years, 2023 and 2025**, and two topics, targets and stakeholders. Each of the eight observations leads to the original clause in the relevant version.

[Download the observations](data/observations.csv) · [Check a source](data/sources.csv) · [Trace an observation to its clauses](data/evidence.csv) · [Read the codebook](codebook.md)

This is edition **0.1.0**, prepared on 27 November 2026.

## Follow an observation to its clauses

Run `python3 trace_observation.py sg-stakeholders-2025 --compare` to inspect the
earlier record and both later guide editions with their exact pinpoints.
The [reading guide](TRACE.md) shows how to make a printable side-by-side
comparison or a machine-readable file. The reader preserves the differences
between the instrument, the evidence role and the coded wording.

## What changed between the two years?

For general sustainability targets, Singapore retained the route for explaining an exclusion in both years. The listing rule and guide serve different purposes: the former identifies a reporting component and the consequence of excluding it, while the latter recommends a coming-year target for each material factor. The guide moved its stakeholder engagement passage from paragraph 3.6 to 3.5. Its call to report material engagement outcomes continued. The distinct climate component has its own rules. [2023 exchange rule](https://rulebook.sgx.com/node/6528/revisions/26623/view) · [2025 exchange rule](https://rulebook.sgx.com/node/6528/revisions/30156/view) · [2023 guide](https://rulebook.sgx.com/node/6532/revisions/26630/view) · [Guide at the end of 2025](https://rulebook.sgx.com/node/6532/revisions/46833/view)

The same ordinary Thai form supplies both observations for each topic. Section 3.1 asks the company to disclose organisational sustainability objectives if it has them. Section 3.2.2 instructs the company to identify key stakeholder groups and summarise their expectations, then recommends explaining its response. A coding scheme that gives every clause the same weight would erase a distinction in the Thai wording. The successor form starts with financial years ending 31 December 2026. [Thai form used here, p. 11](https://publish.sec.or.th/nrs/9731s.pdf#page=11) · [Successor form, cover](https://publish.sec.or.th/nrs/11029s.pdf)

## A comparison to reproduce

Suppose a report names its suppliers and says what they expect. Has the company also told readers what came of the discussion? Look for the evidence before assigning a score.

1. Filter [the observations](data/observations.csv) to `stakeholders` and join them to [the evidence](data/evidence.csv) by `observation_id`.
2. Compare `sg-stakeholders-2023` with `sg-stakeholders-2025`. Read the last sentence of the second paragraph of the engagement provision in each guide. Did the instruction change when its number changed?
3. For `th-stakeholders-2025`, separate what section 3.2.2 says about identifying groups and expectations from what it says about the company’s response. Check the Thai verbs and the reporting period before using the English coding.

The comparison turns on three different facts. Knowing what a supplier expected tells us little about how the company responded or what the engagement achieved. A reader who assigns a single mark for mentioning suppliers loses both distinctions. These observations code instruments. They cannot tell us whether a particular company complied.

[Follow the question into the case law and enforcement record](https://alberttansinhon.com/asean-esg-law/) in Albert Tan Sin Hon’s guide to ESG law and governance in ASEAN.

## Check the work

Download the CSVs to examine them in a spreadsheet, or run the following from this directory with Python 3. The comparison works offline.

```sh
python3 validate.py
python3 validate.py --compare targets
python3 validate.py --compare stakeholders
```

Two AI readers separately inspected primary sources for 2025 before comparing findings. Their original accounts and the editorial comparison are available below. The 2023 baseline comes from the earlier RegNav case. All eight observations await independent human legal review. The archive covers the wording of instruments, with no sample of company filings or enforcement decisions. [First reading](review/coder-a.md) · [Second reading](review/coder-b.md) · [Reconciliation](review/reconciliation.md) · [2023 RegNav case at its original revision](https://github.com/Albertito-AI/policykit/tree/6cf01002e4b151c7304a58871682ccaa14a2d41a/cases/singapore-thailand-disclosure-2023)

## Cite a finding

For the legal rule, cite the original instrument, its version and the pinpoint in the evidence table. To credit this dataset, cite the RegNav project, *Sustainability disclosure in Singapore and Thailand*, the observation ID and the Git commit used. For example, use `sg-targets-2025` to identify the 2025 Singapore targets observation. On GitHub, press **y** on the observations file to obtain the permanent link to your revision. [Citation metadata](CITATION.cff)

Albert Tan Sin Hon’s article examines the wider question of how similar disclosure standards can produce different routes to accountability. The dataset was developed later as a research and teaching companion. [Article and publication details, University of Groningen](https://research.rug.nl/en/publications/converging-standards-divergent-accountability-sustainability-repo/) · [Author’s ORCID](https://orcid.org/0009-0001-8996-7933)

## Attribution and permissions

Albert Tan Sin Hon maintains RegNav. The comparative coding and working English translations were prepared with AI assistance. SGX and the Thai authorities publish their own texts, which are linked at source. For reuse of original RegNav materials, consult the existing project terms or contact the maintainer. [RegNav rights statement](https://github.com/Albertito-AI/policykit/blob/6cf01002e4b151c7304a58871682ccaa14a2d41a/RIGHTS.md)
