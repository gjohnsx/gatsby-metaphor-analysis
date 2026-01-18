# MIP/MIPVU + CMT Pipeline Specification

## Overview

A rigorous, academically defensible skills pipeline for analyzing metaphors in *The Great Gatsby* using the Metaphor Identification Procedure (MIP/MIPVU) and Conceptual Metaphor Theory (CMT).

**Goal**: Produce a 10-page (3000-3500 word) literary analysis essay with:
- Explicit, replicable metaphor identification methodology
- Conceptual metaphor clustering (4 systems)
- Quantitative evidence (counts and frequencies)
- Historical context integration
- Appendix table of coded metaphors

---

## Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  /mip-research                                                          │
│       │                                                                 │
│       ▼                                                                 │
│  mip-analysis/research-notes.md                                         │
│       │                                                                 │
│       ▼                                                                 │
│  /mip-annotate  ←─── [Task tool spawns 9 parallel subagents]            │
│       │              Each processes one chapter                         │
│       ▼                                                                 │
│  mip-analysis/annotations/chapter-01.json                               │
│  mip-analysis/annotations/chapter-02.json                               │
│  ...                                                                    │
│  mip-analysis/annotations/chapter-09.json                               │
│       │                                                                 │
│       ▼                                                                 │
│  /mip-cluster                                                           │
│       │                                                                 │
│       ▼                                                                 │
│  mip-analysis/cmt-systems.json                                          │
│  mip-analysis/cmt-summary.md                                            │
│       │                                                                 │
│       ▼                                                                 │
│  /mip-outline                                                           │
│       │                                                                 │
│       ▼                                                                 │
│  mip-analysis/outline.md                                                │
│       │                                                                 │
│       ▼                                                                 │
│  /mip-draft                                                             │
│       │                                                                 │
│       ▼                                                                 │
│  mip-analysis/essay/analysis.md                                         │
│       │                                                                 │
│       ▼                                                                 │
│  /mip-verify                                                            │
│       │                                                                 │
│       ├──► mip-analysis/essay/analysis.md (verified)                    │
│       ├──► mip-analysis/essay/appendix.md                               │
│       └──► mip-analysis/essay/verification-report.md                    │
│       │                                                                 │
│       ▼                                                                 │
│  /mip-pdf                                                               │
│       │                                                                 │
│       └──► mip-analysis/essay/analysis.pdf                              │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Skills Specification

### 1. `/mip-research`

**Purpose**: Gather scholarly context and establish analytical framework

**Inputs**: None (starts fresh)

**Process**:
1. Web search for scholarly analyses of Gatsby metaphors
2. Identify which metaphor systems scholars discuss most
3. Establish seed systems for CMT clustering:
   - DESIRE/ASPIRATION AS LIGHT/VISION
   - MORAL DECAY AS WASTE/ASH/DUST
   - THE PAST AS SPATIAL DISTANCE
   - (Allow 1-2 additional to emerge)
4. Collect historical context (Jazz Age, 1925, consumer culture, postwar disillusionment)

**Output**: `mip-analysis/research-notes.md`

```markdown
# Research Notes

## Seed Metaphor Systems (from scholarship)
1. DESIRE AS LIGHT (green light, Daisy's glow, etc.)
2. MORAL DECAY AS WASTE (Valley of Ashes, dust, etc.)
3. TIME AS SPATIAL MOVEMENT (reaching across water, etc.)
4. [Potential additional systems]

## Historical Context
- Jazz Age context for each system
- Scholarly sources and key insights

## MIP/CMT Methodology Reference
[Embedded definitions - see below]
```

---

### 2. `/mip-annotate`

**Purpose**: Identify metaphorical expressions using MIP procedure

**Input**: Single chapter file (e.g., `book/chapters/chapter-01.txt`)

**Orchestration**:
- Parent skill uses Task tool to spawn 9 parallel subagents
- Each subagent runs `/mip-annotate` on one chapter
- All run concurrently for speed

**MIP Procedure (embedded in skill)**:
```
For each candidate expression:
1. Establish CONTEXTUAL MEANING in this specific passage
2. Determine BASIC MEANING (more concrete, bodily, historically older)
3. If contextual meaning contrasts with basic meaning but is
   understandable BY COMPARISON, mark as METAPHORICAL
```

**MIPVU Categories**:
- `indirect`: Single word used metaphorically
- `direct`: Explicit comparison (simile, "like", "as")
- `implicit`: Implied metaphor (personification, etc.)

**Output**: `mip-analysis/annotations/chapter-XX.json`

```json
{
  "chapter": 1,
  "total_passages_analyzed": 45,
  "metaphors_identified": 12,
  "annotations": [
    {
      "id": "ch1-001",
      "location": {
        "chapter": 1,
        "paragraph": 3,
        "quote": "stretched out his arms toward the dark water"
      },
      "lexical_unit": "stretched out his arms",
      "contextual_meaning": "Yearning for unattainable future/Daisy",
      "basic_meaning": "Physical arm extension to reach something",
      "mip_decision": true,
      "mipvu_type": "indirect",
      "source_domain": "PHYSICAL REACHING",
      "target_domain": "DESIRE/ASPIRATION",
      "function": ["characterization", "theme"],
      "notes": "First appearance of reaching motif"
    }
  ]
}
```

**Annotation Target**: ~8-15 metaphors per chapter (40-80 total)

---

### 3. `/mip-cluster`

**Purpose**: Cluster annotations into conceptual metaphor systems

**Inputs**: All `mip-analysis/annotations/chapter-*.json` files

**Process**:
1. Read all annotation JSONs
2. Group by source→target domain mappings
3. Merge similar mappings (e.g., REACHING/GRASPING → PHYSICAL MOTION)
4. Rank systems by:
   - Frequency (number of instances)
   - Distribution (appears across multiple chapters)
   - Thematic centrality (connects to American Dream, decay, etc.)
5. Select top 4 systems by frequency
6. Generate quantitative summary

**Outputs**:

`mip-analysis/cmt-systems.json`:
```json
{
  "total_metaphors": 67,
  "systems": [
    {
      "name": "DESIRE AS LIGHT/VISION",
      "source_domain": "LIGHT/VISION",
      "target_domain": "DESIRE/ASPIRATION",
      "instance_count": 18,
      "chapters_present": [1, 3, 5, 7, 9],
      "key_expressions": ["green light", "gleaming", "glow", "eyes"],
      "exemplar_quotes": [
        {"quote": "...", "chapter": 1, "annotation_id": "ch1-005"}
      ],
      "function_distribution": {
        "theme": 12,
        "characterization": 8,
        "tone": 4
      }
    }
  ],
  "additional_systems_found": [
    {"name": "...", "instance_count": 5, "reason_excluded": "Below threshold"}
  ]
}
```

`mip-analysis/cmt-summary.md`:
```markdown
# CMT Clustering Results

## Quantitative Summary
- Total metaphors identified: 67
- Chapters analyzed: 9
- Systems identified: 6
- Systems selected for analysis: 4

## Selected Metaphor Systems

### 1. DESIRE AS LIGHT/VISION (18 instances)
- Chapters: 1, 3, 5, 7, 9
- Key expressions: green light, gleaming, glow, eyes
- Primary functions: theme (67%), characterization (44%)
- Jazz Age connection: [context]

[Continue for all 4 systems]

## Systems Documented But Not Analyzed
- [System name]: 5 instances (below threshold)
```

---

### 4. `/mip-outline`

**Purpose**: Structure the essay based on CMT systems

**Inputs**:
- `mip-analysis/cmt-systems.json`
- `mip-analysis/cmt-summary.md`
- `mip-analysis/research-notes.md`

**Process**:
1. Craft thesis unifying the 4 metaphor systems
2. Sequence systems for analytical arc
3. Map quotes from annotations to sections
4. Plan methodology section (~400 words)
5. Budget words for each section

**Output**: `mip-analysis/outline.md`

```markdown
# Essay Outline

## Thesis
Fitzgerald's interlocking metaphor systems—light, ash, temporal distance,
and [fourth]—construct the American Dream as a structure of desire that
produces its own impossibility.

## Word Budget (3250 words total)

| Section | Target | Running |
|---------|--------|---------|
| Introduction | 300 | 300 |
| Methodology | 400 | 700 |
| System 1: Light/Vision | 500 | 1200 |
| System 2: Waste/Ash | 500 | 1700 |
| System 3: Time/Space | 500 | 2200 |
| System 4: [Fourth] | 500 | 2700 |
| Conclusion | 350 | 3050 |

## Section Details

### I. Introduction (~300 words)
- Hook: [specific image or question]
- Context: 1925, Jazz Age, Fitzgerald's method
- Thesis: [full statement]
- Roadmap: Four systems, methodology preview

### II. Methodology (~400 words)
- MIP procedure definition
- Sampling strategy (all 9 chapters)
- CMT framework
- What this approach reveals

### III-VI. [Metaphor System Sections]
For each:
- System definition and mapping
- Key passages (3-4 quotes from annotations)
- Development across chapters
- Jazz Age historical connection
- Thematic function

### VII. Conclusion (~350 words)
- How systems interact
- What this reveals about the novel's central tension
- Significance for understanding American Dream
```

---

### 5. `/mip-draft`

**Purpose**: Generate polished academic prose

**Inputs**:
- `mip-analysis/outline.md`
- `mip-analysis/cmt-systems.json`
- `mip-analysis/annotations/*.json`

**Process**:
1. Follow outline structure precisely
2. Hit word targets (±50 words per section)
3. Integrate quotes with MIP-informed analysis
4. Maintain academic register (present tense, third person)
5. Weave historical context throughout

**Writing Guidelines**:
- Each quote followed by analysis showing:
  - Contextual vs basic meaning contrast
  - Source→target domain mapping
  - Function (theme, characterization, tone)
- Transitions show how systems interact
- Quantitative claims backed by annotation data

**Output**: `mip-analysis/essay/analysis.md`

**Citation Format**: MLA
- Novel: `(Fitzgerald, Ch. X)`
- Scholarly: `(Author Page)` or footnotes

---

### 6. `/mip-verify`

**Purpose**: Verify accuracy and generate appendix

**Inputs**:
- `mip-analysis/essay/analysis.md`
- `book/chapters/*.txt` (local source files)
- `mip-analysis/annotations/*.json`

**Process**:
1. Extract all quotes from essay
2. Verify each against local chapter files (not web)
3. Check MIP claims match annotation data
4. Verify quantitative claims are accurate
5. Generate appendix table
6. Assess argument coherence

**Outputs**:

`mip-analysis/essay/verification-report.md`:
```markdown
# Verification Report

## Quote Accuracy
- Total quotes: X
- Verified: X
- Corrections made: X

## Quantitative Claims
- "18 instances of light metaphor" → Verified (annotations show 18)
- [etc.]

## Coherence Assessment
- Thesis threading: [Strong/Adequate/Weak]
- Evidence support: [Strong/Adequate/Weak]
- Transitions: [Strong/Adequate/Weak]

## Corrections Made
[List any corrections applied to analysis.md]
```

`mip-analysis/essay/appendix.md`:
```markdown
# Appendix: Metaphor Annotation Summary

## Methodology
This analysis used the Metaphor Identification Procedure (MIP)
developed by the Pragglejaz Group (2007) to identify metaphorical
expressions across all nine chapters of *The Great Gatsby*.

## Summary Statistics
- Chapters analyzed: 9
- Total metaphors identified: 67
- Metaphor systems: 4

## Sample Annotations

| Ch. | Quote (truncated) | Source Domain | Target Domain | Type |
|-----|-------------------|---------------|---------------|------|
| 1 | "stretched out his arms..." | PHYSICAL REACHING | DESIRE | indirect |
| 1 | "single green light" | LIGHT/VISION | HOPE | indirect |
[Continue for ~15-20 representative examples]

## Metaphor System Distribution

| System | Count | Chapters |
|--------|-------|----------|
| DESIRE AS LIGHT | 18 | 1,3,5,7,9 |
| DECAY AS WASTE | 14 | 2,7,8,9 |
[etc.]
```

---

### 7. `/mip-pdf`

**Purpose**: Generate PDF from final essay

**Inputs**:
- `mip-analysis/essay/analysis.md`
- `mip-analysis/essay/appendix.md`

**Process**:
1. Combine essay + appendix
2. Run pandoc with appropriate template
3. Generate PDF

**Command**:
```bash
pandoc mip-analysis/essay/analysis.md mip-analysis/essay/appendix.md \
  -o mip-analysis/essay/analysis.pdf \
  --pdf-engine=xelatex \
  -V geometry:margin=1in \
  -V fontsize=12pt \
  -V linestretch=2
```

**Output**: `mip-analysis/essay/analysis.pdf`

---

## Embedded Definitions

### MIP (Metaphor Identification Procedure)

From Pragglejaz Group (2007):

1. Read the entire text to establish general understanding
2. Determine lexical units
3. For each lexical unit:
   a. Establish its meaning in context (contextual meaning)
   b. Determine if it has a more basic meaning in other contexts
      - More basic = more concrete, bodily, precise, historically older
   c. If contextual meaning contrasts with basic meaning but is
      understandable by comparison, mark as metaphorical

### MIPVU Extensions

From Steen et al. (2010):

- **Indirect metaphor**: Single word used metaphorically (most common)
- **Direct metaphor**: Explicit comparison using "like", "as", etc.
- **Implicit metaphor**: Reference to metaphor without full expression

### Conceptual Metaphor Theory (CMT)

From Lakoff & Johnson (1980):

- Metaphor is not just language but thought
- Conceptual metaphors map SOURCE DOMAIN → TARGET DOMAIN
- Source: typically concrete, bodily, experiential
- Target: typically abstract, complex, less directly experienced
- Multiple linguistic expressions can instantiate same conceptual mapping

---

## File Structure

```
mip-analysis/
├── research-notes.md           # Phase 1 output
├── annotations/
│   ├── chapter-01.json
│   ├── chapter-02.json
│   ├── ...
│   └── chapter-09.json
├── cmt-systems.json            # Phase 3 output
├── cmt-summary.md
├── outline.md                  # Phase 4 output
└── essay/
    ├── analysis.md             # Phase 5 output
    ├── appendix.md             # Phase 6 output
    ├── verification-report.md
    └── analysis.pdf            # Phase 7 output
```

---

## Execution Sequence

```bash
# Phase 1: Research
/mip-research
# Review: mip-analysis/research-notes.md

# Phase 2: Annotation (parallel via Task tool)
/mip-annotate
# Review: mip-analysis/annotations/*.json

# Phase 3: Clustering
/mip-cluster
# Review: mip-analysis/cmt-summary.md

# Phase 4: Outline
/mip-outline
# Review: mip-analysis/outline.md

# Phase 5: Draft
/mip-draft
# Review: mip-analysis/essay/analysis.md

# Phase 6: Verify
/mip-verify
# Review: verification-report.md, appendix.md

# Phase 7: PDF
/mip-pdf
# Final: mip-analysis/essay/analysis.pdf
```

---

## Design Decisions

### Why Chapter Sampling (All 9)?
- Comprehensive coverage strengthens claims
- Quantitative assertions more credible with full dataset
- MIP procedure ensures consistency across chapters

### Why JSON for Annotations?
- Programmatically queryable for clustering
- Structured data enables accurate counts
- Can auto-generate appendix table

### Why 4 Metaphor Systems?
- Framework suggests 3-5 for 10-page paper
- 4 allows ~500 words per system = sufficient depth
- Top 4 by frequency = objective selection

### Why Local File Verification?
- Chapter files already exist (`book/chapters/`)
- No network dependency
- Faster verification

### Why Hybrid CMT (Seed + Discover)?
- Seed systems ground analysis in scholarship
- Allows discovery if data supports novel patterns
- Balances rigor with originality

---

## Quality Criteria

### For Annotations
- Each metaphor has complete MIP reasoning
- Source/target domains clearly identified
- Function tagged (theme/characterization/tone)

### For Essay
- Thesis is arguable, not obvious
- Every claim backed by annotation data
- Quantitative assertions are accurate
- Methodology section is clear and citable
- Historical context integrated (not segregated)
- MLA citations throughout

### For Appendix
- Representative sample (15-20 examples)
- Shows range across chapters and systems
- Demonstrates methodology concretely

---

## Notes

- **No translations**: Unlike original pipeline, this focuses on English essay only
- **Human-in-the-loop**: Each phase produces reviewable output before proceeding
- **Gatsby-specific**: Optimized for this text; not designed for general reuse
- **Parallel annotation**: Task tool enables concurrent chapter processing
