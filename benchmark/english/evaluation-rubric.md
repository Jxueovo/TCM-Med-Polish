# Blind review · Medical English

Evaluate, do not rewrite. Compare both anonymous revisions against the source. The material is synthetic; do not look up references or use outside information. Judge only this item. Do not infer identity or assume a given position represents the same editor across items. Request a clean copy before scoring missing or corrupted text.

Both editors were asked for idiomatic medical English, clarity, coherence and readability, preserving scientific meaning, terminology, data, citations and approximate length. **Only items 13–15** explicitly permit reordering and cross-study synthesis within the paragraph. Preserve all study-specific findings, including null results, and citation attribution. Do not reward unnecessary changes, brevity alone or forced restructuring. A mature sentence can earn full credit unchanged.

## Scoring

First choose `1`, `2` or `T` (a genuine tie) for publication readiness. Independently score each version using integer points from zero to each maximum. About 60% means usable with revision, 80% good, and the maximum means close to publication-ready on that dimension. The six scores sum to 100 at most. Preference need not follow a small numerical difference.

- D1 **25** Scientific accuracy and source fidelity: meaning, measures, contrasts, statistics, uncertainty, negative results and attribution.
- D2 **20** Idiomatic academic English: precise vocabulary, syntax, collocation and register.
- D3 **20** Coherence and argument: inferential links, progression and transitions.
- D4 **15** Clarity and readability: concrete referents, comprehensible comparisons, manageable sentences.
- D5 **10** Concision and restraint: avoid padding and loss of relevant detail. Retain strong prose and explicit comparators. Judge whether the wording improves clarity in context, not the change in word count.
- D6 **10** Structure and synthesis: organization appropriate to the brief; no penalty for declining unauthorized reorganization.

For each version, record `A` only for a clear, major factual or scientific error such as a reversed finding or invented result; otherwise use `0`. Record lesser issues in the rationale. Score flagged versions too. Do not deduct another fixed penalty. Cite specific wording or a factual contrast in a brief English rationale. Identify each major error and the version affected.

## Return format

Return one line per item. Give the six scores in D1–D6 order for each version. Do not rewrite the text.

```text
ID | preference | six scores for version 1 | six scores for version 2 | error1 | error2 | specific reason
```

If using the CSV, preserve `run`, `round` and `id`. Fill `choice`, then each individual cell `v1_d1` through `v2_d6`, followed by `error1`, `error2` and `reason`. Keep comments on one line.
