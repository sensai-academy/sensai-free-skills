# Claim Source Checker: separate evidence from missing proof

**Synthetic input:** Claims: Aster lamp weighs 315 g. Aster lamp lasts exactly 7 hours. Aster lamp includes a cable. Manual: “Aster lamp weighs 315 g and lasts up to 7 hours.”

**One prompt:** Check which claims the following source actually backs. Claims: Aster lamp weighs 315 g. Aster lamp lasts exactly 7 hours. Aster lamp includes a cable. Manual: “Aster lamp weighs 315 g and lasts up to 7 hours.”

**Model result (Claude Code / Sonnet 5.5, first three columns):**

| Claim | Verdict | Source and exact quote |
|---|---|---|
| Aster lamp weighs 315 g. | **supports** | Manual: "Aster lamp weighs 315 g" |
| Aster lamp lasts exactly 7 hours. | **partially** | Manual: "lasts up to 7 hours" |
| Aster lamp includes a cable. | **does not support** | — |

**Limit:** Silence about the cable does not mean none is included. The skill compares text; it does not authenticate the manual.
