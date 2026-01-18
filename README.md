# Metaphor Analysis of *The Great Gatsby*: An AI Orchestration Demo

## What This Is

This repository demonstrates AI-assisted literary analysis: a rigorous essay on metaphors in *The Great Gatsby*, produced through an orchestrated pipeline of Claude Code skills.

The point isn't just the essay—it's **the process**: how to orchestrate multiple AI phases, each with a specific purpose, with human direction and full transparency.

---

## The Workflow

### Phase 1: Methodology Research (ChatGPT 5.2 Pro)

Started by asking ChatGPT 5.2 Pro: *"What's the most academically sound method for analyzing metaphors in literature?"*

After 16 minutes of reasoning, it recommended:
1. **MIP/MIPVU** (Metaphor Identification Procedure) — a research-tested protocol for identifying metaphorical language
2. **Conceptual Metaphor Theory + historical context** — for interpretation

This established a defensible scholarly framework.

### Phase 2: Requirements Interview (Claude + `/spec-interview`)

Used Claude Code's [`/spec-interview`](.claude/skills/spec-interview/SKILL.md) skill to capture implementation decisions:
- Sampling strategy (all 9 chapters vs. subset)
- Automation level (human-in-the-loop vs. fully automated)
- Output formats (markdown essay, PDF, translations)
- Skill architecture

**Output**: [`MIP-PIPELINE-SPEC.md`](MIP-PIPELINE-SPEC.md)

### Phase 3: Essay Pipeline Execution (Claude Code)

TBD

---

## Repository Structure

```
├── .claude/skills/           # Skill definitions (6 skills)
│   ├── research-gatsby/
│   ├── outline-essay/
│   ├── draft-essay/
│   ├── verify-essay/
│   ├── translate-essay/
│   └── verify-translation/
├── book/chapters/            # Great Gatsby text by chapter (source)
├── essay/
│   ├── analysis.md           # Main essay (2,847 words)
│   ├── executive-summary.md  # 200-word summary
│   └── verification-report.md
├── translations/
│   ├── analysis-spanish.md
│   ├── analysis-mandarin.md
│   └── translation-verification.md
├── research-notes.md         # Research phase output
├── outline.md                # Essay structure with word budget
├── MIP-PIPELINE-SPEC.md      # Original technical specification
├── CLAUDE.md                 # Project instructions for Claude
└── README.md                 # This file
```

---

## Why This Approach

This workflow demonstrates responsible AI integration:

1. **Right tool for each task** — Deep reasoning (ChatGPT 5.2 Pro) for methodology; structured execution (Claude Code skills) for pipeline
2. **Human accountability** — I made the decisions; AI executed phases
3. **Full transparency** — Every step documented, outputs verifiable
4. **Reproducible** — Skills are code; anyone can examine and re-run them
5. **Verification built in** — Quotes checked against source text; translations back-translated

The goal isn't to hide AI involvement—it's to show AI used *well*.

---

*Prepared as supplementary material for the Treasury AI Specialist position.*
