# EAV Extractor: capture only what the note says

**Synthetic input:** Kite lamp weighs 315 g and runs for up to 7 hours. The note omits charge time.

**One prompt:** Pull the structured specs out of this note with exact quotes: Kite lamp weighs 315 g and runs for up to 7 hours. The note omits charge time.

**Model result (Claude Code / Sonnet 5.5):**

| Entity | Attribute | Value | Source quote |
| --- | --- | --- | --- |
| Kite lamp | Weight | 315 g | "Kite lamp weighs 315 g" |
| Kite lamp | Runtime | Up to 7 hours | "runs for up to 7 hours" |

**Gap:** The note omits charge time. It says, "The note omits charge time."

**Limit:** The output records claims in the note, not measured performance. It cannot supply an unreported charge time.
