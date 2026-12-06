# Lexical Expander: distinguish synonyms from related hardware

**Synthetic input:** The word “latch” in a gate-repair note.

**One prompt:** Suggest other terms for a latch in a gate repair note and label how they relate to latch.

**Model result (Claude Code / Sonnet 5.5, selected rows):**

| Term | Relationship | Why it fits |
|---|---|---|
| catch | near synonym | Often used for a simple device that holds a gate shut. It can also mean just the receiving piece, so check the meaning in your note. |
| fastener | broader category | Covers any hardware that holds the gate closed. It is less specific than latch. |
| thumb latch | subtype | A latch worked by pressing a thumb lever. |
| strike plate | part | The plate or receiver on the post that the latch engages. |

**Limit:** A related part or subtype is not a drop-in replacement. The list says nothing about search frequency.
