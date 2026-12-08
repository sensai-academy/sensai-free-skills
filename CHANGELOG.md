# Changelog

## Unreleased

- Add a root `skills/` folder with copies of the eight skills, a Claude Code plugin and marketplace manifest, and a Gemini CLI extension manifest. Existing client folders are unchanged.
- Document plugin marketplace and skills CLI installs. Artifact checks now require the `skills/` copies to match `.claude/skills/` and validate the manifests. No skill instructions changed.

## v1.2.0

- Add a before-and-after image with a text alternative, model-output examples for all eight skills, and the artifact badge in the export source.
- Publish paired synthetic comparisons with and without each skill for Claude Code and Codex, with blinded model grading and per-pair results.
- Keep Cursor discovery and behavior marked as not verified. No skill instructions changed.

## v1.1.0

- Add Claim Source Checker for comparing pasted claims with labeled excerpts, without authenticating the sources.
- Refine skill descriptions, add three worked examples and document how to install one skill or use the portable ZIP.
- Publish synthetic evaluation fixtures, including failed attempts, and add offline artifact checks for POSIX and Windows.

## v1.0.0

- Add seven standalone text skills for rewriting, evidence review, and vocabulary and query brainstorming.
- Include a canonical skill tree, local client aliases, and a ZIP option without symlinks.
