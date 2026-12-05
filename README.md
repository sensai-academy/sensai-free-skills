# SensAI Free Skills

Seven free Agent Skills for editing content, organizing evidence, and brainstorming search phrases. Each handles one task using the text you give your agent. The skills make no external requests and don't require a SensAI account or API key. Your agent may still need a model account, and may send your input to its model provider. Review the output before you use it; these skills don't predict rankings or citations.

## Before → after

**Before:** “We tried a morning pickup last month. After reviewing the trial, the library will move Saturday pickup from noon to 10 a.m. on June 6, if the side entrance has reopened.”

**After:** “Saturday library pickup moves from noon to 10 a.m. on June 6 if the side entrance has reopened. The library made the decision after last month's morning pickup trial.”

## Install and try one skill

Clone the version you want, or download the matching ZIP and checksum from Releases:

```sh
git clone --branch v1.0.0 https://github.com/sensai-academy/sensai-free-skills.git
cd sensai-free-skills
```

Open the folder in your client and start a fresh session. In Pi, run `pi --approve` from this folder to enable project skills for that session, or load the canonical folder explicitly with `pi --skill ./.claude/skills`. Try “Put the library's pickup decision up front” with the **Before** text above. For an existing project, copy just the skill folder you need (for example, `.claude/skills/bluf-generator`) from the canonical `.claude/skills/` directory into your client's skills folder. Don't overwrite your existing project instructions.

| Client | Workspace skills folder | Instructions file |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `CLAUDE.md` |
| Codex | `.agents/skills/` | `AGENTS.md` |
| Pi | `.agents/skills/` | `AGENTS.md` |
| Cursor | `.cursor/skills/` | `AGENTS.md` |
| Gemini CLI | `.gemini/skills/` | `GEMINI.md` |
| OpenCode | `.opencode/skills/` | `AGENTS.md` |
| GitHub Copilot | `.github/skills/` | `.github/copilot-instructions.md` |

**Windows, or anywhere symlinks are unavailable:** Use `sensai-free-skills-v1.0.0-portable.zip`. Extract into a fresh folder and enable viewing hidden folders if needed. Claude Code uses the extracted `.claude/skills/` as-is. For other clients, copy the skill folder(s) from `.claude/skills/` into the appropriate real folder from the table. If the client expects an instructions file other than `AGENTS.md`, copy the contents of `AGENTS.md` there. Don't install multiple copies for the same client. No system policy changes are needed. Compare the ZIP's SHA-256 (for example, `Get-FileHash` with `-Algorithm SHA256` on Windows) with its `.sha256` file before extracting.

## Pick a task

| Skill | Try asking | Output | Limit |
| --- | --- | --- | --- |
| [BLUF Generator](.claude/skills/bluf-generator/SKILL.md) | Put the decision in the first sentence. | Decision-first rewrite | Won't choose between conflicting decisions. |
| [Chunk Optimizer](.claude/skills/chunk-optimizer/SKILL.md) | Rewrite these sections so each makes sense on its own. | Standalone sections and unresolved references | Won't guess what an unclear reference means. |
| [EAV Extractor](.claude/skills/eav-extractor/SKILL.md) | Extract entity, attribute, and value triples with evidence quotes. | Evidence table and gaps | Extracts claims; doesn't verify them. |
| [E-E-A-T Evaluator](.claude/skills/eeat-evaluator/SKILL.md) | Which credibility claims are supported by this passage? | Evidence, gaps, and suggestions across four dimensions | No identity verification or scores. |
| [Information Density Checker](.claude/skills/information-density-checker/SKILL.md) | Cut filler while keeping every fact and caveat. | Marked filler and a tightened rewrite | Won't invent specifics. |
| [Lexical Expander](.claude/skills/lexical-expander/SKILL.md) | For “latch” in a gate repair note, list related terms and how they relate. | Terms labeled as synonyms, parts, subtypes, or other relations | Contextual suggestions, not frequency estimates. |
| [Query Expansion](.claude/skills/query-expansion/SKILL.md) | Brainstorm search phrases for “felt vs cork desk mat” by intent. | Groups of hypothetical queries | No observed searches or search volumes. |

## Verification scope

On December 5, 2026, we ran 21 synthetic cases each on Claude Code 2.1.335 and Codex CLI 0.172.0. Some content and automatic activation checks did not pass in these runs. Results can vary by model and client; this is not evidence of search performance. If your client does not select the skill automatically, invoke it explicitly.

## Updates and license

See the [changelog](CHANGELOG.md). The skills and examples are [MIT-licensed](LICENSE); that does not grant permission to imply endorsement by SensAI. For feedback, use a synthetic example instead of posting private material.

[Get examples and release updates](https://sensai.io/en/free-skills/?utm_source=github&utm_medium=readme&utm_campaign=free_skills)

[Learn the full workflow with SensAI Global](https://sensai.io/en)
