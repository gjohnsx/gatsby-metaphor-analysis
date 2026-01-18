# Gatsby Metaphor Analysis

Literary analysis of *The Great Gatsby* for a Treasury AI Specialist job application. Demonstrates responsible AI-assisted work with full transparency, using a skills-based pipeline.

## Skills Pipelines

### MIP Pipeline (Systematic Metaphor Analysis)

The MIP (Metaphor Identification Procedure) pipeline applies CMT (Conceptual Metaphor Theory) methodology:

1. `/mip-research` → Research Gatsby metaphor scholarship, establish seed CMT systems
2. `/mip-annotate` → Parallel annotation of 9 chapters (spawns 9 subagents)
3. `/mip-cluster` → Cluster metaphors into 4 major CMT systems
4. `/mip-outline` → Structure essay with thesis and word budgets
5. `/mip-draft` → Write full academic essay (~3250 words)
6. `/mip-verify` → Verify quotes, validate claims, generate appendix
7. `/mip-pdf` → Generate final PDF via pandoc

Output: `mip-analysis/` directory with research notes, 9 annotation JSON files, CMT analysis, essay, appendix, and PDF.

### Original Pipeline

6 custom skills for general essay workflow:

1. `/research-gatsby` → Gather scholarly sources and quotes
2. `/outline-essay` → Structure the argument
3. `/draft-essay` → Write the full essay
4. `/verify-essay` → Check accuracy, generate summary
5. `/translate-essay` → Spanish and Mandarin translations
6. `/verify-translation` → Back-translate to verify

Skills are defined in `.claude/skills/`. See [ORCHESTRATION.md](ORCHESTRATION.md) for full architecture details.

## Structure

```
├── .claude/skills/          ← Skill definitions
│   └── mip-pipeline/        ← MIP analysis skills (7 phases)
├── book/chapters/           ← Source text (chapter-01.txt through chapter-09.txt)
├── mip-analysis/            ← MIP pipeline output
│   ├── research-notes.md
│   ├── annotations/         ← chapter-01.json through chapter-09.json
│   ├── cmt-systems.json
│   ├── cmt-summary.md
│   ├── outline.md
│   └── essay/
│       ├── analysis.md
│       ├── appendix.md
│       ├── verification-report.md
│       └── analysis.html
├── essay/                   ← English essay and summary
├── translations/            ← Spanish and Mandarin versions
├── references/              ← Bibliography
├── research-notes.md        ← Research phase output
├── outline.md               ← Outline phase output
├── methodology.md           ← AI workflow documentation
└── ORCHESTRATION.md         ← Skills architecture documentation
```

## Conventions

**Citations**: Chapter-based (Project Gutenberg source) — `(Fitzgerald, Ch. 3)`

**Translations**: Keep original English quotes, provide translation in brackets. Back-translate key passages to verify.

**Word targets**: ~2500-3000 words for main essay, 200 words for executive summary.

## Commands

**MIP Pipeline** (systematic metaphor analysis):
```
/mip-research → /mip-annotate → /mip-cluster → /mip-outline → /mip-draft → /mip-verify → /mip-pdf
```
Or use the `mip-orchestrator` agent to run all 7 phases automatically.

**Original Pipeline** (general essay):
```
/research-gatsby → /outline-essay → /draft-essay → /verify-essay → /translate-essay → /verify-translation
```

Generate PDFs: `pandoc essay/analysis.md -o essay/analysis.pdf`
