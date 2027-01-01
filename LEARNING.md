# Did the instruction disappear when the paragraph moved?

**A 20-minute exercise in comparing disclosure texts**

A researcher reports that the Singapore stakeholder passage disappeared in 2025. She searched for paragraph 3.6. Her colleague points to two 2025 entries in the evidence table and counts two new instructions. Before you read the dataset’s answer, decide what each researcher has counted.

## Follow the words

Open the three versions of SGX Mainboard Practice Note 7.6 below. Search each for “material outcomes”. Record the paragraph, the object of disclosure, the word indicating what the issuer should do and any qualification. Compare the final sentence of the second paragraph under the relevant number.

| Version in the source register | Paragraph you found | What the sentence asks the issuer to report |
| --- | --- | --- |
| [Version used for 2023](https://rulebook.sgx.com/node/6532/revisions/26630/view) | | |
| [January 2025 version](https://rulebook.sgx.com/node/6532/revisions/46805/view) | | |
| [August 2025 version](https://rulebook.sgx.com/node/6532/revisions/46833/view) | | |

Now use the [codebook](codebook.md) to choose a change class. Write one sentence correcting both researchers. Then find `sg-stakeholders-2025` in [evidence.csv](data/evidence.csv) and [observations.csv](data/observations.csv). Explain why your row counts differ.

## Compare your answer

The passage appears in **3.6 in the 2023 version and 3.5 in both 2025 versions**. In each, “should” concerns reporting the material outcomes of engagement. A list of meetings alone would leave the reader asking what came of them.

One possible correction is “The same recommendation on material outcomes appears under a new paragraph number, and the two 2025 source entries document its presence in two editions.” The dataset codes `renumbered_same_reading`. Each observation combines one jurisdiction, one topic and one calendar financial year. The two evidence rows support **one** 2025 observation. This comparison leaves changes elsewhere in the guide open.

## Test the coding rule in Thailand

Read the two rows for `th-stakeholders-2025` linked to `th-form-2023`. Both point to section 3.2.2 on printed page 11. One is marked `instruction` and one `qualification`. Would “describe stakeholder engagement” preserve what the dataset records? Explain the other two evidence rows attached to this observation.

**Answer.** In the dataset’s working English reading, the company is directed to identify key stakeholder groups and summarise their expectations. Describing how it responds is a recommendation. The shorter label loses the distinction between what the groups expect and what the company does. The two remaining rows concern which version applies. The [source register](data/sources.csv) identifies the instruments, and the [comparison of the two readings](review/reconciliation.md) identifies the Thai verbs to check.

## Check the scope

From the repository root, run the following with Python 3 or inspect the tables directly.

```sh
python3 validate.py --compare stakeholders
```

Edition 0.1.0 contains eight observations, nine source records and 21 evidence links. The validator checks the records and their connections. Independent human review of the readings, including the working translations, remains pending. The records contain neither issuer filings nor enforcement decisions. A conclusion about compliance would require a different evidence base.

[Return to the dataset](README.md)
