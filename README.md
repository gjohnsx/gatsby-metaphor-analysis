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

### Phase 3: MIP Pipeline Execution (Claude Code Orchestrator)

Executed a 7-phase systematic metaphor analysis pipeline:

| Phase | Skill | Output | Description |
|-------|-------|--------|-------------|
| 1 | `/mip-research` | `research-notes.md` | Scholarly foundation, 4 seed CMT systems |
| 2 | `/mip-annotate` | 9 JSON files | **Parallel annotation** — 9 subagents processed chapters concurrently |
| 3 | `/mip-cluster` | `cmt-systems.json` | Clustered 100 metaphors into 4 conceptual systems |
| 4 | `/mip-outline` | `outline.md` | Essay structure with word budgets |
| 5 | `/mip-draft` | `analysis.md` | 3,422-word academic essay |
| 6 | `/mip-verify` | `verification-report.md` | All 35 quotes verified against source text |
| 7 | `/mip-pdf` | `analysis.html` | PDF-ready output |

**Key result**: 100 metaphors identified, clustered into 4 CMT systems:
- WEALTH IS PERFORMANCE (32%)
- DESIRE IS LIGHT (28%)
- MORAL DECAY IS PHYSICAL WASTE (22%)
- TIME IS SPACE (18%)

---

## Repository Structure

```
├── .claude/skills/              # Skill definitions
│   ├── mip-pipeline/            # MIP analysis (7 phases)
│   │   ├── mip-research/
│   │   ├── mip-annotate/
│   │   ├── mip-cluster/
│   │   ├── mip-outline/
│   │   ├── mip-draft/
│   │   ├── mip-verify/
│   │   └── mip-pdf/
│   └── [original pipeline skills...]
├── book/chapters/               # Source text (9 chapters)
├── mip-analysis/                # ⭐ MIP Pipeline Output
│   ├── research-notes.md        # Scholarly framework
│   ├── annotations/             # 9 chapter JSON files (100 metaphors)
│   ├── cmt-systems.json         # Clustered CMT analysis
│   ├── cmt-summary.md           # Human-readable CMT summary
│   ├── outline.md               # Essay structure
│   └── essay/
│       ├── analysis.md          # Main essay (3,422 words)
│       ├── appendix.md          # 20-sample MIP annotations
│       └── verification-report.md
├── MIP-PIPELINE-SPEC.md         # Technical specification
├── CLAUDE.md                    # Project instructions
└── README.md
```

---

## Why This Approach

This workflow demonstrates responsible AI integration:

1. **Right tool for each task** — Deep reasoning (ChatGPT 5.2 Pro) for methodology; structured execution (Claude Code skills) for pipeline
2. **Human accountability** — I made the decisions; AI executed phases
3. **Full transparency** — Every step documented, outputs verifiable
4. **Reproducible** — Skills are code; anyone can examine and re-run them
5. **Verification built in** — Quotes checked against source text; translations back-translated
6. **Scalable architecture** — The skills pattern can be adapted to other Treasury use cases (document analysis, policy review, compliance checking)

The goal isn't to hide AI involvement—it's to show AI used *well*.

---

## Why This Demonstrates AI Readiness for Treasury

This project directly addresses the **IT Specialist (AI)** role requirements:

| Job Requirement | Demonstrated Here |
|-----------------|-------------------|
| **Implement AI solutions** (Selective Factor) | Orchestrated multi-phase pipeline with parallel subagent execution |
| **Agile/DevSecOps practices** | Skills-based architecture with verification gates between phases |
| **Attention to Detail** | Quote verification against source text; MIP/MIPVU scholarly protocol |
| **Problem Solving** | Multi-model strategy: ChatGPT for methodology research → Claude for execution |
| **Transparency & Accountability** | Every phase documented; human directed all decisions |

### Multi-Model Orchestration Pattern

```
┌─────────────────────┐     ┌─────────────────────┐
│   ChatGPT 5.2 Pro   │     │     Claude Code     │
│  (Deep Reasoning)   │ ──▶ │  (Skill Execution)  │
│                     │     │                     │
│  "What methodology  │     │  7-phase pipeline   │
│   is academically   │     │  with 9 parallel    │
│   defensible?"      │     │  annotation agents  │
└─────────────────────┘     └─────────────────────┘
        16 min                    Automated
       reasoning               with human gates
```

This mirrors enterprise AI deployment: **strategic reasoning** (policy, methodology) separated from **structured execution** (pipelines, automation).

---

*Prepared as supplementary material for the Treasury AI Specialist position.*
