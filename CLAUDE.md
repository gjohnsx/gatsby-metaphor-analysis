# CLAUDE.md

This file provides guidance to Claude Code when working in this repository.

## Project Purpose

Literary analysis of *The Great Gatsby* for a Treasury AI Specialist job application. Demonstrates responsible AI-assisted work with full transparency about methodology, using a skills-based pipeline architecture.

## Skills Pipeline

This project uses 6 custom skills in sequence:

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

Run skills in sequence:
```
/research-gatsby
/outline-essay
/draft-essay
/verify-essay
/translate-essay
/verify-translation
```

Generate PDFs: `pandoc analysis.md -o analysis.pdf`
