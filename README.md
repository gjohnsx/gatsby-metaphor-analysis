# Metaphor Analysis of *The Great Gatsby*

Demo for the Treasury AI Specialist position. I used Claude Code skills to build an orchestrated pipeline that analyzes metaphors in *The Great Gatsby* and produces an academic essay.

---

## The Workflow

### Phase 1: Methodology Research (ChatGPT 5.2 Pro)

I started by asking ChatGPT 5.2 Pro: *"What's the most academically sound method for analyzing metaphors in literature?"*

After 16 minutes of reasoning, it recommended:
1. **MIP/MIPVU** (Metaphor Identification Procedure) — a research-tested protocol for identifying metaphorical language
2. **Conceptual Metaphor Theory + historical context** — for interpretation

This established a defensible scholarly framework.

### Phase 2: Requirements Interview (`/spec-interview`)

I use the `/spec-interview` skill constantly. I got it from [Thariq (trq212)](https://x.com/trq212/status/2005315275026260309) at Anthropic. It uses the AskUserQuestionTool to interview you about implementation decisions, which gives me way more control over the final spec than just prompting. I used it here to nail down sampling, automation, outputs, and skill architecture.

Output: [`MIP-PIPELINE-SPEC.md`](MIP-PIPELINE-SPEC.md)

### Phase 3: MIP Pipeline Execution (Claude Code Orchestrator)

I ran a 7-phase metaphor analysis pipeline:

| Phase | Skill | Output | Description |
|-------|-------|--------|-------------|
| 1 | `/mip-research` | `research-notes.md` | Scholarly foundation, 4 seed CMT systems |
| 2 | `/mip-annotate` | 9 JSON files | Parallel annotation: 9 subagents processed chapters concurrently |
| 3 | `/mip-cluster` | `cmt-systems.json` | Clustered 100 metaphors into 4 conceptual systems |
| 4 | `/mip-outline` | `outline.md` | Essay structure with word budgets |
| 5 | `/mip-draft` | `analysis.md` | 3,422-word academic essay |
| 6 | `/mip-verify` | `verification-report.md` | All 35 quotes verified against source text |
| 7 | `/mip-pdf` | `analysis.html` | PDF-ready output |

Result: 100 metaphors identified, clustered into 4 CMT systems:
- WEALTH IS PERFORMANCE (32%)
- DESIRE IS LIGHT (28%)
- MORAL DECAY IS PHYSICAL WASTE (22%)
- TIME IS SPACE (18%)

### Phase 4: Translation Pipeline

I built a 3-skill pipeline to translate the essay:

| Skill | Output | Description |
|-------|--------|-------------|
| `/translate-extract` | `quote-registry.json` | Extracted 42 Fitzgerald quotes with chapter references |
| `/translate-lookup` | `quote-translations.json` | Aligned official Spanish/Chinese translations from published texts |
| `/translate-essay` | `analysis-es.md`, `analysis-zh.md` | Full academic translations with official quotes inserted |

Academic integrity requires using published translations, not AI-generated ones. The pipeline extracts quotes, looks up their official translations, then inserts them into the translated essay.

Output:
- Spanish: Full essay (3,400+ words) + executive summary (212 words)
- Mandarin Chinese: Full essay (8,000+ characters) + executive summary (~200 characters)
- Quote registry: 42 quotes with official translations in both languages

---

## Deliverables

| Requirement | Deliverable | Location |
|-------------|-------------|----------|
| 10-page metaphor analysis with citations | 3,422-word academic essay | [`mip-analysis/essay/analysis.md`](mip-analysis/essay/analysis.md) |
| 200-word executive summary | 199-word summary | [`mip-analysis/essay/executive-summary.md`](mip-analysis/essay/executive-summary.md) |
| Spanish translation (essay) | Full translation | [`translations/spanish/analysis-es.md`](translations/spanish/analysis-es.md) |
| Spanish translation (summary) | 212-word summary | [`translations/spanish/executive-summary-es.md`](translations/spanish/executive-summary-es.md) |
| Mandarin translation (essay) | Full translation | [`translations/mandarin/analysis-zh.md`](translations/mandarin/analysis-zh.md) |
| Mandarin translation (summary) | ~200-character summary | [`translations/mandarin/executive-summary-zh.md`](translations/mandarin/executive-summary-zh.md) |

---

## Repository Structure

```
├── .claude/
│   ├── skills/                  # 12 skills total
│   │   ├── mip-research/        # MIP pipeline (7 phases)
│   │   ├── mip-annotate/
│   │   ├── mip-cluster/
│   │   ├── mip-outline/
│   │   ├── mip-draft/
│   │   ├── mip-verify/
│   │   ├── mip-pdf/
│   │   ├── translate-extract/   # Translation pipeline (3 phases)
│   │   ├── translate-lookup/
│   │   ├── translate-essay/
│   │   ├── spec-interview/ 
│   └── agents/
│       └── mip-orchestrator.md  # Runs full pipeline
├── book/
│   ├── chapters/                # English source (9 chapters)
│   ├── chapters-es/             # Official Spanish translation
│   └── chapters-chinese/        # Official Chinese translation
├── mip-analysis/                # MIP pipeline output
│   ├── research-notes.md
│   ├── annotations/             # 9 chapter JSON files (100 metaphors)
│   ├── cmt-systems.json
│   ├── cmt-summary.md
│   ├── outline.md
│   └── essay/
│       ├── analysis.md          # Main essay (3,422 words)
│       ├── executive-summary.md
│       ├── appendix.md
│       └── verification-report.md
├── translations/                # Translation pipeline output
│   ├── quote-registry.json
│   ├── quote-translations-es.json
│   ├── quote-translations-zh.json
│   ├── spanish/
│   │   ├── analysis-es.md
│   │   └── executive-summary-es.md
│   └── mandarin/
│       ├── analysis-zh.md
│       └── executive-summary-zh.md
├── MIP-PIPELINE-SPEC.md
├── CLAUDE.md
└── README.md
```

---

## Why This Approach

I used different tools for different jobs: ChatGPT 5.2 Pro for figuring out methodology, Claude Code skills for execution. Everything is documented and reproducible. Quotes are verified against source text. The skills pattern could adapt to other Treasury use cases like document analysis or compliance checking.
