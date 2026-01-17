# AI Orchestration Architecture

This document describes the skills-based pipeline used to produce this literary analysis. The architecture demonstrates structured AI-assisted work with clear phase separation, verification steps, and full transparency.

## Why This Architecture?

This project was created as supplementary material for a Treasury AI Specialist application. The goal is not just to produce an essay, but to demonstrate:

1. **Thoughtful AI orchestration** — Breaking complex tasks into specialized phases
2. **Quality control thinking** — Built-in verification at multiple stages
3. **Transparency** — Every intermediate artifact visible, every decision documented
4. **Responsible AI use** — Human judgment directs the process; AI executes phases

## Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│    /research-gatsby                                             │
│         │                                                       │
│         ▼                                                       │
│    research-notes.md ──────────────────────┐                    │
│         │                                   │                   │
│         ▼                                   │                   │
│    /outline-essay                           │                   │
│         │                                   │                   │
│         ▼                                   │                   │
│    outline.md ─────────────────────────┐    │                   │
│         │                               │   │                   │
│         ▼                               │   │                   │
│    /draft-essay ◄───────────────────────┴───┘                   │
│         │                                                       │
│         ▼                                                       │
│    essay/analysis.md                                            │
│         │                                                       │
│         ▼                                                       │
│    /verify-essay                                                │
│         │                                                       │
│         ├──► essay/analysis.md (verified)                       │
│         ├──► essay/executive-summary.md                         │
│         └──► essay/verification-report.md                       │
│                   │                                             │
│                   ▼                                             │
│    /translate-essay                                             │
│         │                                                       │
│         ├──► translations/spanish/analysis-es.md                │
│         ├──► translations/spanish/executive-summary-es.md       │
│         ├──► translations/mandarin/analysis-zh.md               │
│         └──► translations/mandarin/executive-summary-zh.md      │
│                   │                                             │
│                   ▼                                             │
│    /verify-translation                                          │
│         │                                                       │
│         └──► translations/verification-report.md                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Skills Detail

### 1. `/research-gatsby`

**Purpose**: Gather scholarly context and textual evidence

**What it does**:
- Searches for academic analyses of Gatsby metaphors
- Identifies which metaphor systems scholars discuss most
- Collects quotes from Project Gutenberg with chapter citations
- Recommends a thesis direction based on findings

**Output**: `research-notes.md`

**Why a separate phase**: Research informs structure. By completing research first, we ensure the outline and draft are grounded in evidence, not assumptions.

---

### 2. `/outline-essay`

**Purpose**: Structure the argument before drafting

**What it does**:
- Refines thesis based on available evidence
- Organizes metaphor analysis into logical sections
- Maps quotes to specific argument points
- Sets word targets for balanced structure

**Input**: `research-notes.md`
**Output**: `outline.md`

**Why a separate phase**: Outlining is thinking. A detailed outline means drafting becomes execution, not invention. It also allows for review before committing to prose.

---

### 3. `/draft-essay`

**Purpose**: Generate polished academic prose

**What it does**:
- Follows outline structure precisely
- Hits word targets for each section
- Integrates quotes with proper analysis
- Maintains consistent academic register

**Inputs**: `outline.md`, `research-notes.md`
**Output**: `essay/analysis.md`

**Why a separate phase**: Drafting is distinct from planning. The skill focuses purely on prose quality, trusting the structure is already sound.

---

### 4. `/verify-essay`

**Purpose**: Quality control before translation

**What it does**:
- Verifies every quote against Project Gutenberg source
- Confirms chapter citations are accurate
- Assesses argument coherence
- Generates 200-word executive summary

**Input**: `essay/analysis.md`
**Outputs**:
- `essay/analysis.md` (corrected if needed)
- `essay/executive-summary.md`
- `essay/verification-report.md`

**Why a separate phase**: Verification requires different thinking than creation. Separating them ensures verification actually happens and is documented.

---

### 5. `/translate-essay`

**Purpose**: Produce Spanish and Mandarin translations

**What it does**:
- Researches standard translations of key terms
- Translates maintaining academic register
- Preserves original quotes with translations in brackets
- Includes translator's notes

**Inputs**: `essay/analysis.md`, `essay/executive-summary.md`
**Outputs**:
- `translations/spanish/analysis-es.md`
- `translations/spanish/executive-summary-es.md`
- `translations/mandarin/analysis-zh.md`
- `translations/mandarin/executive-summary-zh.md`

**Why a separate phase**: Translation is a specialized task requiring attention to terminology consistency and register.

---

### 6. `/verify-translation`

**Purpose**: Check translation accuracy via back-translation

**What it does**:
- Selects key passages (thesis, main claims, complex analysis)
- Back-translates to English independently
- Compares with original to identify semantic drift
- Verifies terminology consistency

**Input**: All translation files
**Output**: `translations/verification-report.md`

**Why a separate phase**: AI translations require verification. Back-translation is an imperfect but useful check that demonstrates quality awareness.

---

## Design Decisions

### Manual invocation over automation

Skills are invoked manually in sequence (`/research-gatsby`, then `/outline-essay`, etc.) rather than automatically chained. This allows:
- Review between phases
- Intervention if output quality is low
- Clear visibility into what each phase produced
- Learning about where the pipeline works well or poorly

### Markdown files for state

All intermediate state is stored in markdown files in the repository:
- Inspectable by humans
- Version-controllable
- Transparent to reviewers
- Serves as documentation of the process

### Verification as first-class concern

Two of six skills are purely verification:
- `/verify-essay` — Checks quotes, citations, argument
- `/verify-translation` — Checks semantic accuracy

This demonstrates that AI-assisted work requires quality control, not just generation.

### Acknowledged limitations

The methodology and verification reports explicitly acknowledge:
- Translations not reviewed by native speakers
- Back-translation is imperfect
- Chapter citations used because Gutenberg lacks page numbers
- AI assistance documented rather than hidden

## How to Use This Pipeline

```bash
# 1. Research phase
/research-gatsby

# 2. Review research-notes.md, then outline
/outline-essay

# 3. Review outline.md, then draft
/draft-essay

# 4. Verify the draft
/verify-essay

# 5. Review verified essay, then translate
/translate-essay

# 6. Verify translations
/verify-translation

# 7. Generate PDFs (manual step)
pandoc essay/analysis.md -o essay/analysis.pdf
pandoc translations/spanish/analysis-es.md -o translations/spanish/analysis-es.pdf
pandoc translations/mandarin/analysis-zh.md -o translations/mandarin/analysis-zh.pdf
```

## File Structure

```
gatsby-metaphor-analysis/
├── .claude/
│   └── skills/
│       ├── research-gatsby/
│       │   └── SKILL.md
│       ├── outline-essay/
│       │   └── SKILL.md
│       ├── draft-essay/
│       │   └── SKILL.md
│       ├── verify-essay/
│       │   └── SKILL.md
│       ├── translate-essay/
│       │   └── SKILL.md
│       └── verify-translation/
│           └── SKILL.md
├── essay/
│   ├── analysis.md
│   ├── executive-summary.md
│   └── verification-report.md
├── translations/
│   ├── spanish/
│   │   ├── analysis-es.md
│   │   └── executive-summary-es.md
│   ├── mandarin/
│   │   ├── analysis-zh.md
│   │   └── executive-summary-zh.md
│   └── verification-report.md
├── research-notes.md
├── outline.md
├── ORCHESTRATION.md          ← You are here
├── methodology.md
└── README.md
```

## What This Demonstrates

For a Treasury AI Specialist role, this architecture demonstrates:

1. **Systems thinking** — Complex tasks decomposed into manageable phases
2. **Quality awareness** — Verification built into the pipeline, not an afterthought
3. **Transparency** — Process fully documented, nothing hidden
4. **Practical AI use** — AI accelerates work; humans direct and verify
5. **Technical fluency** — Comfortable with structured prompting, tooling, documentation

The essay is the artifact. The orchestration is the demonstration.
