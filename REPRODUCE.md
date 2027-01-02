# Singapore and Thailand disclosure data · Reproducibility exercise

**An issuer states a policy without a target. What can an observer code as missing?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/sg-th-disclosure-data/tree/7ec3119d7af4e0620b6aba960a81a8fd39b49809). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Compare the same topic and reporting year across the rule, guide and form. Trace the observation to its clause and record the authority of each instrument.

**Boundary of the conclusion**
An omission in a dataset does not by itself demonstrate non-compliance.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/sg-th-disclosure-data/blob/7ec3119d7af4e0620b6aba960a81a8fd39b49809/README.md)
- [codebook.md](https://github.com/Albertito-AI/sg-th-disclosure-data/blob/7ec3119d7af4e0620b6aba960a81a8fd39b49809/codebook.md)
- [TRACE.md](https://github.com/Albertito-AI/sg-th-disclosure-data/blob/7ec3119d7af4e0620b6aba960a81a8fd39b49809/TRACE.md)
- [data/observations.csv](https://github.com/Albertito-AI/sg-th-disclosure-data/blob/7ec3119d7af4e0620b6aba960a81a8fd39b49809/data/observations.csv)
- [data/evidence.csv](https://github.com/Albertito-AI/sg-th-disclosure-data/blob/7ec3119d7af4e0620b6aba960a81a8fd39b49809/data/evidence.csv)
- [data/sources.csv](https://github.com/Albertito-AI/sg-th-disclosure-data/blob/7ec3119d7af4e0620b6aba960a81a8fd39b49809/data/sources.csv)

## Compare the workflow

Filter the same disclosure panel by country and year. Trace each apparent omission to the recorded source.

Use [OpenRefine facets](https://openrefine.org/docs/manual/facets) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correctly classified observations and time to locate the supporting passage.
- **Scope** The comparison measures retrieval. A legal reviewer must interpret the provision.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
6c58c43c3e9a42218767eeaf060a3f2230c99234e91d6e42b592be7993c27b68  README.md
112e1a05aca1b5df7613aa254a80d9df60b897b72a2a3bd83e558b3893a5a01b  codebook.md
7800e1921a370204c6c51f7393ff1393a394cd68f6cc44275a188024401617e3  TRACE.md
0e61165e2127d8017f6edc098bb6e735df5b38979b653d0977c929b1bc175c30  data/observations.csv
c58fd38d7c98d1f833a9df521b2ed3b7a0610f928a739c131f092d1dd98f7df9  data/evidence.csv
8265ab921c2e64b40bd149f8d1f1532ab54746007c0f5236633de45a71d69947  data/sources.csv
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
