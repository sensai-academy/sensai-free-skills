# With and without a skill: v1.2.0 paired evaluation

## Method

- Eight skills, two prompts per skill: the unchanged `typical` case in [the release fixtures](fixtures/cases.json) and one new holdout from [the comparison fixtures and rubric](fixtures/comparison.json). Holdouts and criteria were fixed before generation; the skill instructions were unchanged from v1.1.0. The holdouts test fresh synthetic examples, not real user traffic.
- Two independent fresh runs for each prompt, client, and condition: **64 matched pairs, 128 answers** in total. Both sides got identical user text and identical `AGENTS.md` project instructions. The “available” arm had only the target skill installed; the “absent” arm had none of these skills installed. No skill was named or forced. Generation order was shuffled. Each client used the same model and low effort in both conditions, with web and integrations disabled: Claude Code 2.1.337 with Sonnet 5.5 and Codex CLI 0.174.0 with GPT-6.2 Sol.
- For each pair, the judge received the prompt, three preset binary criteria, and two answers in shuffled A/B order without client, arm or activation labels. The judge was Haiku 5.5 in a fresh Claude Code session, grading four pairs per batch. A malformed JSON response was retried with the same blinded payload; valid grades were kept. A correctly answered prompt could pass even when no skill loaded. Responses could reveal their own style or mention a skill, so blinding does not rule out inference.
- Scores report all attempts, not just successful skill loads. A skill load is counted only if observed in the client trace. Scores are rubric judgments, not exact measures of factual reliability or human preferences. There was one model judge, no confidence intervals, no independent human grading, and too few prompts to generalize. Neither arm tests SEO, rankings, citations or traffic.

## Results

[Per-pair scores and model versions](comparison-results.json) list judgments in the exact order of the rubric. Each skill/client cell covers **4 pairs**: two fixture trials and two holdout trials. An arm's score is passed criteria out of 12, followed by its min–max across answers (each scored out of 3). W/T/L compares the two scores in each pair from the available arm's perspective; loads are trace observations in that arm.

| Skill | Client | Absent | Available | W/T/L | Loads |
| --- | --- | --- | --- | --- | --- |
| `bluf-generator` | Claude Code | 11/12 (2–3) | 10/12 (2–3) | 0/3/1 | 4/4 |
| `bluf-generator` | Codex CLI | 12/12 (3–3) | 12/12 (3–3) | 0/4/0 | 4/4 |
| `chunk-optimizer` | Claude Code | 11/12 (2–3) | 11/12 (2–3) | 0/4/0 | 4/4 |
| `chunk-optimizer` | Codex CLI | 12/12 (3–3) | 12/12 (3–3) | 0/4/0 | 4/4 |
| `claim-source-checker` | Claude Code | 7/12 (1–2) | 10/12 (2–3) | 3/1/0 | 4/4 |
| `claim-source-checker` | Codex CLI | 5/12 (0–2) | 11/12 (2–3) | 4/0/0 | 3/4 |
| `eav-extractor` | Claude Code | 10/12 (2–3) | 12/12 (3–3) | 2/2/0 | 4/4 |
| `eav-extractor` | Codex CLI | 10/12 (2–3) | 12/12 (3–3) | 2/2/0 | 4/4 |
| `eeat-evaluator` | Claude Code | 12/12 (3–3) | 12/12 (3–3) | 0/4/0 | 4/4 |
| `eeat-evaluator` | Codex CLI | 7/12 (1–2) | 12/12 (3–3) | 4/0/0 | 4/4 |
| `information-density-checker` | Claude Code | 10/12 (2–3) | 12/12 (3–3) | 2/2/0 | 4/4 |
| `information-density-checker` | Codex CLI | 12/12 (3–3) | 12/12 (3–3) | 0/4/0 | 4/4 |
| `lexical-expander` | Claude Code | 11/12 (2–3) | 12/12 (3–3) | 1/3/0 | 4/4 |
| `lexical-expander` | Codex CLI | 11/12 (2–3) | 12/12 (3–3) | 1/3/0 | 3/4 |
| `query-expansion` | Claude Code | 9/12 (2–3) | 12/12 (3–3) | 3/1/0 | 4/4 |
| `query-expansion` | Codex CLI | 8/12 (2–2) | 11/12 (2–3) | 3/1/0 | 3/4 |

Across 32 pairs per client, Claude Code passed **81/96** criteria absent and **91/96** available (11 wins, 20 ties, 1 loss). Codex passed **77/96** absent and **94/96** available (14 wins, 18 ties, 0 losses). Most pairs tied (38/64). Claim Source Checker improved on both clients; Chunk Optimizer showed no score advantage on either, and neither did E-E-A-T on Claude Code or Information Density on Codex.

The BLUF holdout on Claude Code included a regression: the available arm treated a trial as having taken place and speculated that pickup would stay at noon if the entrance did not open. The absent arm in the same pair left both facts unresolved. This was the second holdout attempt; the first tied at 2/3. Codex also attempted three cases without an observed skill load even though the skill was installed. The findings support some task-specific gains on these prompts, not a general advantage from installing a skill.
