# Changelog

## 1.0.0 — First public release

- Bilingual medical editing and Chinese-to-English translation, with specialist guidance for integrative medicine.
- Five standalone chat guides, 25 bilingual prompt pairs, examples, reusable templates and an optional text comparison tool.
- Includes the development benchmark and routing checks. The editorial rules match rc.8.

## 1.0.0-rc.8 — prior candidate

- Review abbreviations separately in both abstracts and the main text. Check statistical typography only where formatting is visible. No new script or Word write access.
- Preserve useful discussion order, study-specific measurements and the force of English claims. Optional inline queries identify only uncertain translations. Updated prompts 18 and 24 and all five portable guides.

## 1.0.0-rc.7 — prior candidate

- Keep natural, complete Chinese sentences in clinical, experimental, TCM and thesis writing. Preserve documented study stages without inferring enrollment from randomization. Applies to the full skill and all five chat guides.
- Assess editorial fit and clarity rather than rewarding word-count reduction. The bilingual review guidance is updated; task texts, scoring weights, permissions and historical results are unchanged.

## 1.0.0-rc.6 — prior candidate

- Bring Auto to Lite and all four specialist chat guides. When asked to polish without detail, choose the focus from the passage and preserve good sentences. Return the original language without routine notes. A short request does not grant permission to translate, reorganize paragraphs or merge references.
- Chat guides use their own embedded rules. There is no multi-file loading or script execution. Full-skill editing logic remains unchanged. New tests check inclusion and boundaries in generated guides, not platform support.

## 1.0.0-rc.5 — prior candidate

- Full skill: when the request is simply “润色一下” or “polish this”, use the passage to select the specialist guide before general language rules. Use Standard as the ceiling; keep strong sentences and original citation positions. Do not infer a diagnosis from a symptom or change the direction of a claim. Return the edited text without routine commentary.
- Only the full entry changes behavior. The five portable guides have new version labels only. References, tools, license, benchmarks and private materials are unchanged.

## 1.0.0-rc.4 — prior candidate

- Route by request and passage. Skip extra reads for mechanical edits. Keep permission and scientific integrity checks at entry. Select a subject guide only when relevant, deduplicate and stop when sufficient.
- Add a scenario index and separate offline routing-trace evaluation with 36 synthetic development tasks. Routing traces and preloaded editing tests answer different questions.
- No changes to the 31 reference texts, portable guide content apart from version labels, checker, licensing or original benchmark tasks.

## 1.0.0-rc.3 — prior candidate

- Add a compact guide plus four self-contained specialist guides. Make the coverage of each explicit. Use only one guide at a time.
- Add paragraph diagnosis, integrative reasoning, medical English usage and sentence editing, source attribution checks, reusable author/journal cards and a glossary template. No automatic persistence or uploads.
- Improve local checker triage and opt-in excerpt location (`--explain`). Treat detected unparsed Word markup as a review item. No Word writing engine.
- Extend benchmark module selection for this version without changing exercise wording. Existing internal tests do not establish general performance.

## 1.0.0-rc.2 — prior candidate

- Identify Jxueovo as developer and maintainer. Credit the earlier workflow separately from the project’s own development. Include the four upstream license texts in the full package and every standalone guide. See [Attribution](ATTRIBUTION.md).
- No editing rules, prompts, benchmark passages or checker logic changed from rc.1.

## 1.0.0-rc.1 — prior candidate

- Added [中文安装教程](docs/installation-zh.md) and [English setup](docs/installation-en.md). Choose a standalone chat guide or a complete project installation, then check with a fictional example.
- Updated the two home pages and the portable builder’s release-candidate version handling. Editing instructions, examples, tests, benchmark material and permissions are unchanged from 0.9.2.

## 0.9.2 — prior candidate

- Added source-based medical translation, TCM relationship and omission review, targeted author queries, three bilingual prompts and separate translation practice cases. The paired editing benchmark retains its passages and scoring.
- Portable guides retain delivery instructions and both MIT notices. Redirected checker output uses UTF-8; an input read error now exits with code 3 instead of 1. No automated bilingual equivalence or Word annotation is claimed.

## 0.9.1 — prior candidate

- Integrated a bilingual medical adaptation of Kiterlin’s MIT-licensed anti-defensive-writing guide into standard editing and the four portable guides. Added a final check for redundant disclaimers while preserving material limitations and real contrasts.
- Benchmark inputs follow the selected skill’s direct-writing requirement. The passages, scoring and older snapshot inputs are unchanged.

## 0.9.0 — prior local candidate

- Added a TCM translation guide, bilingual translation and source-assisted revision prompts, optional registers, and four standalone subsets for chat tools.
- Added local Chinese review cues for some role, priority, phase, condition and frequency changes. No automated medical or translation validation.
- Separated source learning from authorized evidence integration. No new upload, retrieval, file-editing or publication permissions.

## 0.8.3 — prior local candidate

- Suggest 3–6 targeted search terms or queries when a central claim needs literature support. Use Chinese, English or both as appropriate. This does not run a search, expand references or replace missing study records. Respect prose-only requests.

## 0.8.2 — prior local candidate

- Clarified how to condense Chinese TCM theory and formula discussions without adding unsupported distinctions. Ask for a relevant source passage or the author's own rationale when it would change the interpretation.
- Updated teaching cases and bilingual prompts 05–06. Editing permissions, experimental reporting, the checker and the benchmark remain unchanged.

## 0.8.1 — prior local candidate

- Added opt-in manuscript consistency review and style calibration from authorized samples. No automatic profile retention or file editing.
- Clarified light, standard, deep and restructuring presets, reverse review and handling of empty English verdicts.
- Added three review priorities and a display filter to the optional checker. Improved detection of dose-first phrases, amount versus endpoint, direct comparisons and outcome priority. Kept the audit interface and exit semantics.

## 0.8.0 — prior local candidate

- Added three English guides on idiom, paragraph flow and manuscript sections, with original clinical and integrative examples.
- Local edits may make supported relationships explicit or render a uniquely defined measurement in an equivalent form. Broad reordering, citation regrouping and substantive corrections remain opt-in.
- Separate phenotypes from mechanistic observations. Check scientific contrasts, adjustment, readouts and local English dose pairs with an expanded review utility.

## 0.7.2 — prior local candidate

- Lead multi-mechanism syntheses with supported directions of change. Follow the opening order with explicit signposts where helpful and keep study-level attribution intact.
- Updated the worked example and prompts. No change to editing permissions or the checker.

## 0.7.1 — prior local candidate

- Preserve the intended claim, genre and supported significance wording. Distinguish professional corrections from copyediting.
- Use topic sentences for multi-strand reviews; keep attribution when switching between scholarly views. Updated the Chinese synthesis examples.
- Evaluate traditional phrasing in context and state functional links directly. No change to permissions or automated checks.

## 0.7.0 — prior local candidate

- Defined evaluation, default sentence edits, requested deep edits within paragraphs and authorized restructuring across paragraphs. Added a TCM terminology guide.
- Added medical negation, comparison, time, unit and label–value checks, plus opt-in `--mode synthesis` for numeric citation groups and simple TeX keys. These are triage signals, not evidence verification.
- Updated both quick starts, added FAQs, unchanged-sentence and three-to-two paragraph examples, and expanded regression coverage. No new external actions or data transfers.

## 0.6.0 — prior local candidate

- Renamed the skill to `tcm-med-polish` (TCM-Med-Polish). Added a Chinese landing page and English quick start.
- New standalone entry point and 16 selective reference modules. Separate language, genre, evidence and section-specific decisions.
- Mixed traditional medicine experiments now support theory-led, result-led or interleaved discussion, with a supported return to therapeutic rationale at the end.
- Default editing keeps the original scale, including for a thorough polish. Added paragraph pairs on disease progression, formula composition and experimental interpretation.
- Added bilingual documentation, five collections of original teaching examples, reference recency and evidence-request guidance, and tests for the local comparison utility.
- Added claim-led synthesis, discipline-specific citation placement and five bilingual worked comparisons.
- Public package excludes personal examples and profile configuration. No hosted service or external action is enabled.

## Earlier local workflow

0.5.0 emphasized Chinese cohesion and comparing versions; 0.4.0 introduced bilingual medical editing and the optional local verification utility. These labels describe local iterations, not prior public releases.
