# EAV: keep missing data out of the facts table

**Synthetic input:** Kite lamp weighs 315 g and runs for up to 7 hours. The note omits charge time.

**Prompt:** Pull structured specs from this note and quote the words that support each one.

| Entity | Attribute | Value | Evidence |
| --- | --- | --- | --- |
| Kite lamp | Weight | 315 g | “weighs 315 g” |
| Kite lamp | Runtime | Up to 7 hours | “runs for up to 7 hours” |

**Missing data:** Charge time is not stated.

**Limit:** This extracts claims from the supplied note; it does not check whether the lamp actually meets the specifications.
