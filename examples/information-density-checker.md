# Information Density Checker: cut emphasis, not the exception

**Synthetic input:** It is truly remarkable that the repair desk opens at 9 a.m. on Fridays, except on the first Friday of each month when it opens at 11 a.m.

**One prompt:** Mark weak language and tighten this without losing facts or caveats: It is truly remarkable that the repair desk opens at 9 a.m. on Fridays, except on the first Friday of each month when it opens at 11 a.m.

**Model result (Claude Code / Sonnet 5.5, excerpts):**

> **Filler to cut**
>
> - "It is truly remarkable that": This is empty opinion that delays the facts. "Truly" is an intensifier, and "remarkable" is an unsupported judgment. The source gives no evidence that the hours are remarkable.

> **Tightened rewrite**
>
> "The repair desk opens at 9 a.m. on Fridays, except on the first Friday of each month, when it opens at 11 a.m."

**Limit:** The input gives no closing time. A tighter rewrite should not supply one.
