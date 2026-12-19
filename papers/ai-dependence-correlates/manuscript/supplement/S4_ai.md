# Supplementary File S4. Use of an AI assistant

Claude Opus 5.5 (`claude-opus-5-5`) and, for the second screening pass, Claude Sonnet 5.5 (`claude-sonnet-5-5`), both at reasoning effort high, ran through Claude Code in headless mode (`claude -p`) with a fixed system prompt, a JSON output schema and no tools; one item per call. Every output is stored with the hash of the system prompt and of the rendered prompt, the model actually used and the Claude Code version. Every label, proposal, type, extracted value and rating was a draft that the reviewer (R1) accepted or corrected.

| Task | Prompt | Items | Run (UTC) | System prompt SHA-256 (first 16) | Claude Code | Models used |
| --- | --- | --- | --- | --- | --- | --- |
| Title and abstract labels, pass 1 | `screening/llm_screener_prompt.md` | 5,056 | 2026-10-16 15:15 to 2026-10-17 05:05 | a90854b93adad579 | 2.1.289 | claude-opus-5-5 |
| Title and abstract labels, pass 2 | `screening/llm_screener_prompt.md` | 5,056 | 2026-10-16 15:15 to 2026-10-17 05:08 | a90854b93adad579 | 2.1.289 | claude-sonnet-5-5 |
| Full-text proposals | `fulltext/ft_prompt.md (tag ai-dependence-ft-prompt-v1.0)` | 451 | 2026-10-17 06:52 to 2026-10-17 10:00 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Full-text proposals, citation searching | `fulltext/ft_prompt.md (same)` | 22 | 2026-10-17 10:55 to 2026-10-17 10:55 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Full-text proposal, late retrieval (D3) | `fulltext/ft_prompt.md (same)` | 1 | 2026-10-17 10:55 to 2026-10-17 10:55 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Instruments of the included reports | `extraction/instr_prompt.md` | 124 | 2026-10-17 10:57 to 2026-10-17 11:00 | 2ff14de2b089022c | 2.1.289 | claude-opus-5-5 |
| Instrument types (drafts) | `extraction/instrument_types.py (system prompt in the script)` | 67 | 2026-10-17 11:04 to 2026-10-17 11:07 | c56ca437242a6a89 | 2.1.289 | claude-opus-5-5 |
| Extraction and risk-of-bias drafts | `extraction/extract_prompt.md (tag ai-dependence-extraction-prompt-v1.0)` | 123 | 2026-10-17 11:32 to 2026-10-18 07:44 | e61d8dd366b7f26b | 2.1.289 | claude-opus-5-5 |
| Revision: title and abstract, update search, pass 1 | `screening/llm_screener_prompt.md (same)` | 1,446 | 2026-12-14 17:09 to 2026-12-14 19:23 | a90854b93adad579 | 2.1.289 | claude-opus-5-5 |
| Revision: title and abstract, update search, pass 2 | `screening/llm_screener_prompt.md (same)` | 1,446 | 2026-12-14 17:09 to 2026-12-14 19:22 | a90854b93adad579 | 2.1.289 | claude-sonnet-5-5 |
| Revision: full-text proposals, reports obtained for the revision | `fulltext/ft_prompt.md (same)` | 122 | 2026-12-15 06:47 to 2026-12-15 08:44 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, reports obtained for the revision (2) | `fulltext/ft_prompt.md (same)` | 6 | 2026-12-15 08:43 to 2026-12-15 08:44 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, update search | `fulltext/ft_prompt.md (same)` | 113 | 2026-12-15 16:49 to 2026-12-15 20:56 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, update search (2) | `fulltext/ft_prompt.md (same)` | 111 | 2026-12-15 20:42 to 2026-12-15 20:56 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, update search (3) | `fulltext/ft_prompt.md (same)` | 14 | 2026-12-16 15:30 to 2026-12-16 15:31 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, update search (4) | `fulltext/ft_prompt.md (same)` | 14 | 2026-12-16 15:48 to 2026-12-16 15:49 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, author replies | `fulltext/ft_prompt.md (same)` | 3 | 2026-12-16 16:22 to 2026-12-16 16:22 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, rule O1 | `fulltext/ft_prompt.md (same)` | 5 | 2026-12-18 13:18 to 2026-12-18 13:18 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, rule O1 (update search) | `fulltext/ft_prompt.md (same)` | 4 | 2026-12-18 13:19 to 2026-12-18 13:19 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: full-text proposals, citation searching | `fulltext/ft_prompt.md (same)` | 15 | 2026-12-18 13:19 to 2026-12-18 13:20 | ac4d1f68d61cbe3c | 2.1.289 | claude-opus-5-5 |
| Revision: instruments of the added reports | `extraction/instr_prompt.md (same)` | 103 | 2026-12-16 17:42 to 2026-12-16 17:49 | 2ff14de2b089022c | 2.1.289 | claude-opus-5-5 |
| Revision: instrument types (drafts) | `extraction/instrument_types.py (same)` | 43 | 2026-12-16 17:50 to 2026-12-16 17:52 | c56ca437242a6a89 | 2.1.289 | claude-opus-5-5 |
| Revision: extraction and risk-of-bias drafts | `extraction/extract_prompt.md (same)` | 103 | 2026-12-16 17:53 to 2026-12-17 04:44 | e61d8dd366b7f26b | 2.1.289 | claude-opus-5-5 |
| Revision: extraction, citation searching | `extraction/extract_prompt.md (same)` | 1 | 2026-12-18 17:22 to 2026-12-18 17:22 | e61d8dd366b7f26b | 2.1.289 | claude-opus-5-5 |

## Agreement with R1

- Title and abstract, blind calibration sample (n = 400, labels hidden from R1): the rule "full text unless both passes exclude" had sensitivity 0.91 (95% CI 0.82–0.97), specificity 0.97 (0.95–0.99), κ 0.87, Gwet's AC1 0.95. It missed 6 records R1 marked unsure and none marked include; the safeguard was triggered, and R1 screened all double exclusions blind (3,834 records; 252 returned to full text).
- Verification with labels shown: 822 records kept by at least one pass; R1 accepted the AI label for 641 and excluded 64.
- Full text: R1 accepted the AI proposal for 463 of 487 reports; no report changed from eligible to not eligible or back.
- Extraction: R1 verified 7,680 drafted values (127 samples, 386 effects) and corrected 1 (1 of 3,596 key values); effects added by R1: 0.
- Supporting quotes found verbatim in the source by script: 383 of 386 for effects and 478 of 497 for key sample fields (`extraction/quote_check.py`).

## Studies added in the revision

- Extraction: R1 verified every drafted value of the added samples (106 corrections in about 8,763 values: nine correlation values, five of them involving the sign; 21 correlations added and 19 removed); the sample from citation searching was verified separately (`extraction/verify_revision2/`).
- Supporting quotes found verbatim: 395 of 413 for effects and 404 of 424 for key sample fields.
- Agreement of the second and third human coders with R1, and the changes after discussion: Supplement S10.
