# Methodology: AI-Assisted Literary Analysis

## Purpose

This document describes the workflow and verification processes used to produce this literary analysis. The goal is full transparency about how AI tools were employed and how quality was ensured.

## Technical Architecture

This project uses a **skills-based pipeline** built with Claude Code's Agent Skills feature. Each phase of work is handled by a specialized skill with defined inputs, outputs, and allowed tools.

For complete technical details, see [ORCHESTRATION.md](ORCHESTRATION.md).

### Pipeline Summary

```
/research-gatsby → research-notes.md
        ↓
/outline-essay → outline.md
        ↓
/draft-essay → essay/analysis.md
        ↓
/verify-essay → verified essay + executive-summary.md
        ↓
/translate-essay → Spanish and Mandarin translations
        ↓
/verify-translation → translation verification report
```

### Why This Architecture?

1. **Phase separation** — Each skill focuses on one type of work (research, structure, prose, verification)
2. **Visible artifacts** — Every phase produces a file that can be reviewed
3. **Built-in verification** — Two of six skills are purely quality control
4. **Reproducibility** — Skills are defined in `.claude/skills/` and can be examined

## Workflow Details

### 1. Research Phase (`/research-gatsby`)

- Web search for scholarly analyses of Gatsby metaphors
- Identification of most analytically rich metaphor systems
- Collection of textual evidence from Project Gutenberg
- Synthesis into recommended thesis direction

**Output**: `research-notes.md`

### 2. Outlining Phase (`/outline-essay`)

- Refinement of thesis based on available evidence
- Organization of metaphor analysis into logical sections
- Mapping of quotes to argument points
- Word budgeting for ~2500-3000 word target

**Output**: `outline.md`

### 3. Drafting Phase (`/draft-essay`)

- Generation of polished academic prose following outline
- Integration of quotes with analytical commentary
- Maintenance of consistent academic register

**Output**: `essay/analysis.md`

### 4. Verification Phase (`/verify-essay`)

- Cross-check of all quotations against Project Gutenberg source
- Validation of chapter citations
- Assessment of argument coherence
- Generation of 200-word executive summary

**Outputs**: Verified essay, `executive-summary.md`, `verification-report.md`

### 5. Translation Phase (`/translate-essay`)

- Research into standard translations of key Gatsby terms
- Translation maintaining academic register
- Preservation of original quotes with translations in brackets
- Translator's notes explaining approach

**Outputs**: Spanish and Mandarin versions of essay and summary

### 6. Translation Verification Phase (`/verify-translation`)

- Back-translation of key passages to English
- Comparison with original to identify semantic drift
- Terminology consistency checks
- Overall quality assessment

**Output**: `translations/verification-report.md`

## Quality Control Measures

### For the English Essay

- **Quote accuracy**: Every quotation verified against Project Gutenberg source text
- **Citation format**: Chapter-based citations `(Fitzgerald, Ch. X)` due to using public domain text
- **Argument coherence**: Assessed via verification skill, documented in report
- **Analytical depth**: Edited to ensure claims are substantiated, not merely asserted

### For Translations

- **Back-translation checks**: Key passages translated back to English to identify semantic drift
- **Terminology consistency**: Key terms verified to be translated the same way throughout
- **Register maintenance**: Academic tone preserved in target languages

### Limitations Acknowledged

- **No page numbers**: Using Project Gutenberg source, which lacks page numbers; chapter citations used instead
- **Translations not native-reviewed**: AI translations verified via back-translation but not reviewed by native speakers
- **Scholarly access**: Limited to publicly available materials via web search
- **Back-translation limitations**: An imperfect verification method, though useful for catching significant drift

## What AI Contributed vs. Human Direction

### AI Contributions

- Research gathering and synthesis
- Draft generation at each phase
- Translation into Spanish and Mandarin
- Verification checks (quote matching, back-translation)

### Human Contributions

- Architecture design (skills pipeline)
- Review between phases
- Editorial judgment on quality
- Decision-making on thesis direction
- Final approval of all content

## Rationale

This methodology reflects the approach I would bring to AI-assisted work in a professional context:

1. **Use AI as a tool, not a replacement** — AI accelerates research and drafting, but human judgment drives quality and direction
2. **Build verification into the process** — Quality control is not an afterthought; two of six phases are purely verification
3. **Document everything** — Transparency about methods enables trust and accountability
4. **Acknowledge limitations** — Honest about what this process can and cannot guarantee

The goal is not to obscure AI involvement but to demonstrate its responsible, structured, effective use.

## Reproducibility

The skills used to produce this analysis are included in the repository at `.claude/skills/`. Anyone with Claude Code can:

1. Examine the skill definitions
2. Understand exactly what instructions were given
3. Re-run the pipeline on similar projects
4. Modify the skills for different use cases

This transparency is intentional: the orchestration itself is part of the demonstration.
