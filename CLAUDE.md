# Gatsby Metaphor Analysis

Literary analysis of *The Great Gatsby* using MIP/CMT methodology. Treasury AI Specialist job application demo.

## Structure

```
book/chapters/           ← Source text (chapter-01.txt through chapter-09.txt)
mip-analysis/            ← Pipeline output
├── annotations/         ← 9 chapter JSON files (100 metaphors)
├── cmt-systems.json     ← 4 clustered CMT systems
├── essay/
│   ├── analysis.md      ← Main essay (3,422 words)
│   ├── appendix.md      ← 20-sample MIP annotations
│   └── verification-report.md
translations/            ← Spanish and Mandarin (in progress)
.claude/skills/              ← 7 MIP skills + translation skills
```

## MIP Pipeline

Run the full pipeline with the `mip-orchestrator` agent, or manually:

```
/mip-research → /mip-annotate → /mip-cluster → /mip-outline → /mip-draft → /mip-verify → /mip-pdf
```

## Conventions

- **Citations**: `(Fitzgerald, Ch. 3)` — Project Gutenberg source, no page numbers
- **Translations**: Keep original English quotes, provide translation in brackets
