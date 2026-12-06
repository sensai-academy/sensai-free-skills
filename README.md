# SensAI Free Skills

[![Artifact checks](https://github.com/sensai-academy/sensai-free-skills/actions/workflows/artifact-checks.yml/badge.svg?branch=main&event=push)](https://github.com/sensai-academy/sensai-free-skills/actions/workflows/artifact-checks.yml)

Eight free Agent Skills for editing content, organizing evidence, and brainstorming search phrases. Each handles one task using the text you give your agent. The skills make no external requests and don't require a SensAI account or API key. Your agent may still need a model account, and may send your input to its model provider. Review the output before you use it; these skills don't predict rankings or citations.

## Before → after

| Before | After |
| --- | --- |
| We tried a morning pickup last month. After reviewing the trial, the library will move Saturday pickup from noon to 10 a.m. on June 6, if the side entrance has reopened. | Saturday library pickup moves from noon to 10 a.m. on June 6 if the side entrance has reopened. The library made the decision after last month's morning pickup trial. |

Text alternative: the rewrite puts the library's new 10 a.m. pickup time and the side-entrance condition before the background about the trial.

## Install and try one skill

Clone the pinned version below, or get the matching ZIP and checksum from the [v1.1.0 release](https://github.com/sensai-academy/sensai-free-skills/releases/tag/v1.1.0):

```sh
git clone --branch v1.1.0 https://github.com/sensai-academy/sensai-free-skills.git
cd sensai-free-skills
```

Open the folder in your client and start a fresh session. Try “Put the library's pickup decision up front” with the **Before** text above. In Pi, use `pi --approve` from this folder or explicitly load the canonical folder with `pi --skill ./.claude/skills`.

**Already have a project?** Copy one skill folder, not the whole repository. For example, copy `.claude/skills/bluf-generator` to `.agents/skills/bluf-generator` in an existing Codex project. Use the destination for your client below; keep your existing project instructions.

| Client | Workspace skills folder | Instructions file |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `CLAUDE.md` |
| Codex | `.agents/skills/` | `AGENTS.md` |
| Pi | `.agents/skills/` | `AGENTS.md` |
| Cursor | `.cursor/skills/` | `AGENTS.md` |
| Gemini CLI | `.gemini/skills/` | `GEMINI.md` |
| OpenCode | `.opencode/skills/` | `AGENTS.md` |
| GitHub Copilot | `.github/skills/` | `.github/copilot-instructions.md` |

**Windows, or anywhere symlinks are unavailable:** Download `sensai-free-skills-v1.1.0-portable.zip` and its `.sha256` file. Compare the hash before extracting into a new folder. In PowerShell:

```powershell
Get-FileHash .\sensai-free-skills-v1.1.0-portable.zip -Algorithm SHA256
Get-Content .\sensai-free-skills-v1.1.0-portable.zip.sha256
Expand-Archive .\sensai-free-skills-v1.1.0-portable.zip -DestinationPath free-skills
```

Claude Code uses the extracted `.claude/skills/` as-is. To add one skill to an existing project, copy it into the appropriate real folder from the table. If using the whole extracted bundle as a new project with another client, keep only the skills in the folder that client reads; don't load the same skill from multiple copies. If needed, copy `AGENTS.md` into the expected instructions file without overwriting existing project rules. No policy changes or symlinks are needed.

## Pick a task

| Skill | Try asking | Output | Limit | Example |
| --- | --- | --- | --- | --- |
| [BLUF Generator](.claude/skills/bluf-generator/SKILL.md) | Put the decision in the first sentence. | Decision-first rewrite | Won't choose between conflicting decisions. | [See the result](examples/bluf.md) |
| [Chunk Optimizer](.claude/skills/chunk-optimizer/SKILL.md) | Rewrite these sections so each makes sense on its own. | Standalone sections and unresolved references | Won't guess what an unclear reference means. | — |
| [Claim Source Checker](.claude/skills/claim-source-checker/SKILL.md) | Do these labeled excerpts back each of these specific claims? | Support verdicts, exact quotes and missing evidence | Checks textual support, not source authenticity. | — |
| [EAV Extractor](.claude/skills/eav-extractor/SKILL.md) | Extract entity, attribute, and value triples with evidence quotes. | Evidence table and gaps | Extracts claims; doesn't verify them. | [See the result](examples/eav.md) |
| [E-E-A-T Evaluator](.claude/skills/eeat-evaluator/SKILL.md) | What credibility signals and gaps do this draft and author bio show? | Evidence, gaps, and suggestions across four dimensions | No identity verification or scores. | — |
| [Information Density Checker](.claude/skills/information-density-checker/SKILL.md) | Cut filler while keeping every fact and caveat. | Marked filler and a tightened rewrite | Won't invent specifics. | — |
| [Lexical Expander](.claude/skills/lexical-expander/SKILL.md) | For “latch” in a gate repair note, list related terms and how they relate. | Terms labeled as synonyms, parts, subtypes, or other relations | Contextual suggestions, not frequency estimates. | — |
| [Query Expansion](.claude/skills/query-expansion/SKILL.md) | Brainstorm search phrases for “felt vs cork desk mat” by intent. | Groups of hypothetical queries | No observed searches or search volumes. | [See the result](examples/query-expansion.md) |

## Verification scope

[Evaluation method and results](evals/README.md) separate offline artifact checks, discovery, explicit invocation, automatic activation, and answer quality. Some cases did not pass. These are synthetic inputs, not evidence of search performance. If your client does not select the skill automatically, invoke it explicitly.

| Client or platform | Discovery | Confirmed run | Not verified |
| --- | --- | --- | --- |
| Claude Code | See case-level discovery | See explicit and automatic cases | Other client/model combinations |
| Codex CLI | See case-level discovery | See explicit and automatic cases | Other client/model combinations |
| Pi | v1.0.0 discovery only | — | v1.1.0 discovery and behavior |
| Cursor Agent CLI | — | — | Discovery and behavior under restricted access |
| Gemini CLI, OpenCode, GitHub Copilot | — | — | Client discovery and behavior |
| Windows portable ZIP | File layout only | SHA-256, native extraction and folder copying checked in staging CI | Client discovery and behavior on Windows |

## Updates and license

See the [changelog](CHANGELOG.md). The skills and examples are [MIT-licensed](LICENSE); that does not grant permission to imply endorsement by SensAI. For feedback, use a synthetic example instead of posting private material.

[Get examples and release updates](https://sensai.io/en/free-skills/?utm_source=github&utm_medium=readme&utm_campaign=free_skills)

[Learn the full workflow with SensAI Global](https://sensai.io/en)
