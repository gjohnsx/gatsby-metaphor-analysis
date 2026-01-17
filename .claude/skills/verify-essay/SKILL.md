---
name: verify-essay
description: Verify a drafted literary analysis essay. Checks quote accuracy against source text, validates citations, assesses argument coherence, and generates executive summary. Use after draft-essay has produced essay/analysis.md.
allowed-tools:
  - Read
  - Grep
  - Glob
  - WebFetch
  - Write
---

# Verify Essay and Generate Summary

You are verifying a drafted literary analysis essay on *The Great Gatsby* and generating an executive summary.

## Prerequisites

Read these files:
1. `essay/analysis.md` - The drafted essay to verify
2. `research-notes.md` - Original research for reference

## Your Tasks

1. **Verify quote accuracy** against Project Gutenberg source
2. **Validate chapter citations**
3. **Assess argument coherence**
4. **Generate 200-word executive summary**

## Verification Process

### Step 1: Extract All Quotes

Read through `essay/analysis.md` and list every quoted passage with its citation.

### Step 2: Verify Against Source

For each quote:
1. Access the Project Gutenberg text of *The Great Gatsby*
2. Locate the quoted passage
3. Verify exact wording matches
4. Confirm chapter number is correct

**Use WebFetch** to access: `https://www.gutenberg.org/files/64317/64317-h/64317-h.htm`

**For each quote, record**:
- Quote as it appears in essay
- Quote as it appears in source (if different)
- Claimed chapter vs. actual chapter
- Status: ✓ Verified / ⚠ Minor discrepancy / ✗ Error

### Step 3: Assess Argument Coherence

Evaluate the essay's logical structure:

**Thesis Check**:
- Is the thesis clearly stated?
- Is it arguable (not obvious)?
- Does it thread through the essay?

**Evidence Check**:
- Does each section support the thesis?
- Is every claim backed by textual evidence?
- Are there unsupported assertions?

**Structure Check**:
- Do sections flow logically?
- Are transitions effective?
- Does the conclusion synthesize (not just summarize)?

### Step 4: Generate Executive Summary

Write a 200-word summary that:
- States the thesis
- Identifies the main metaphor systems analyzed
- Summarizes the key argument
- Notes the significance/conclusion

**Word count must be exactly 200 words (±10).**

## Outputs

### 1. Verification Report

Write to `essay/verification-report.md`:

```markdown
# Essay Verification Report

## Quote Accuracy Check

| # | Quote (first 30 chars...) | Cited | Actual | Status |
|---|--------------------------|-------|--------|--------|
| 1 | "stretched out his arm..." | Ch. 1 | Ch. 1 | ✓ Verified |
| 2 | "..." | Ch. X | Ch. X | Status |

### Quote Details

**Quote 1**: [Full quote if there's a discrepancy]
- Essay version: "..."
- Source version: "..."
- Issue: [Description]

[Continue for any quotes with issues]

## Citation Summary
- Total quotes checked: X
- Verified accurate: X
- Minor discrepancies: X
- Errors requiring correction: X

---

## Argument Coherence Assessment

### Thesis
- **Statement**: [Quote the thesis]
- **Clarity**: [Clear / Somewhat clear / Unclear]
- **Arguability**: [Strong / Moderate / Weak]

### Section-by-Section Assessment

**Section II: [Title]**
- Main claim: [What it argues]
- Evidence support: [Strong / Adequate / Weak]
- Connection to thesis: [Direct / Indirect / Unclear]

[Continue for each section]

### Transitions
- Quality: [Smooth / Adequate / Choppy]
- Notes: [Specific observations]

### Conclusion
- Synthesis quality: [Strong / Adequate / Weak]
- New material introduced: [Yes/No - should be No]

---

## Issues Found

### Critical (must fix)
- [List any errors that must be corrected]

### Recommended (should fix)
- [List improvements that would strengthen the essay]

### Minor (optional)
- [List small polish items]

---

## Overall Assessment

[2-3 sentence summary of essay quality and verification status]

**Recommendation**: [Ready for translation / Needs revision first]
```

### 2. Corrected Essay (if needed)

If errors are found, write corrected version to `essay/analysis.md`.

Document corrections made at the top of the verification report.

### 3. Executive Summary

Write to `essay/executive-summary.md`:

```markdown
# Executive Summary

[Exactly 200 words (±10) summarizing the essay's thesis, analysis, and significance]

---

*Word count: XXX*
```

## Quality Standards

- **Thorough verification**: Every quote checked, not sampled
- **Honest assessment**: Note real issues, don't rubber-stamp
- **Actionable feedback**: Issues described specifically enough to fix
- **Precise summary**: 200 words, captures essence of argument

## What Success Looks Like

After verification:
1. Every quote confirmed accurate or corrected
2. Clear assessment of argument strength
3. Any issues documented with solutions
4. 200-word summary captures the essay's contribution
5. Essay ready for translation phase
