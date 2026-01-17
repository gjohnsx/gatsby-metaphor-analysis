---
name: verify-translation
description: Verify translated essays via back-translation. Checks key passages by translating back to English and comparing with original. Use after translate-essay has produced translations.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
---

# Verify Translations via Back-Translation

You are verifying the Spanish and Mandarin translations of a literary analysis essay on *The Great Gatsby*.

## Prerequisites

Read these files:
1. `essay/analysis.md` - Original English essay
2. `translations/spanish/analysis-es.md` - Spanish translation
3. `translations/mandarin/analysis-zh.md` - Mandarin translation
4. `essay/executive-summary.md` - Original English summary
5. `translations/spanish/executive-summary-es.md` - Spanish summary
6. `translations/mandarin/executive-summary-zh.md` - Mandarin summary

## Your Task

Verify translation quality by:
1. **Back-translating key passages** to English
2. **Comparing** with original to identify semantic drift
3. **Checking terminology consistency** throughout each translation
4. **Flagging significant discrepancies**

## Verification Process

### Step 1: Identify Key Passages

Select passages that are critical for meaning preservation:

**Must verify**:
- Thesis statement
- Main claim of each section (topic sentences)
- Most complex analytical passages
- Conclusion's synthesis statement

**Should verify (sample)**:
- 2-3 additional analytical passages
- Executive summary thesis

**Total**: ~8-10 passages per language

### Step 2: Back-Translate to English

For each selected passage:
1. Read the Spanish or Mandarin version
2. Translate it back to English independently
3. Do NOT look at the original while back-translating

### Step 3: Compare with Original

For each back-translated passage:
1. Compare with the original English
2. Assess semantic fidelity:
   - ✓ **Accurate**: Same meaning, may differ in phrasing
   - ⚠ **Minor drift**: Slight semantic shift, meaning still clear
   - ✗ **Significant issue**: Meaning changed, could mislead reader

### Step 4: Check Terminology Consistency

For each translation, verify that key terms are translated consistently:

**Check these terms**:
- "green light"
- "Valley of Ashes"
- "Eyes of Doctor T.J. Eckleburg"
- "American Dream"
- "metaphor" (or equivalent literary term)
- Any essay-specific analytical terms

Search for each term in the translation and confirm same translation used throughout.

### Step 5: Overall Assessment

Rate each translation:
- **High quality**: Minor or no issues, suitable for submission
- **Acceptable**: Some drift but meaning preserved, acknowledged limitations
- **Needs revision**: Significant issues that should be corrected

## Output

Write to `translations/verification-report.md`:

```markdown
# Translation Verification Report

## Methodology

Back-translation verification of key passages to identify semantic drift.
Passages selected: thesis, section claims, complex analysis, conclusion synthesis.

---

## Spanish Translation Assessment

### Back-Translation Checks

#### Passage 1: Thesis Statement

**Original English**:
> "[Thesis from essay/analysis.md]"

**Spanish Version**:
> "[Thesis from translations/spanish/analysis-es.md]"

**Back-translated to English**:
> "[Your independent translation back to English]"

**Assessment**: ✓ Accurate / ⚠ Minor drift / ✗ Issue
**Notes**: [Any observations]

---

#### Passage 2: [Section Title] - Main Claim

[Same structure]

---

[Continue for all selected passages]

---

### Terminology Consistency Check

| Term | Expected Translation | Consistent? | Notes |
|------|---------------------|-------------|-------|
| green light | luz verde | ✓ Yes / ✗ No | [Variations found] |
| Valley of Ashes | Valle de las Cenizas | ✓ Yes / ✗ No | |
| American Dream | Sueño Americano | ✓ Yes / ✗ No | |
| [Continue] | | | |

### Spanish Translation Summary

- **Passages checked**: X
- **Accurate**: X
- **Minor drift**: X
- **Issues**: X

**Overall Rating**: [High quality / Acceptable / Needs revision]

**Notes**: [Overall observations about Spanish translation quality]

---

## Mandarin Translation Assessment

### Back-Translation Checks

[Same structure as Spanish section]

---

### Terminology Consistency Check

| Term | Expected Translation | Consistent? | Notes |
|------|---------------------|-------------|-------|
| green light | 绿灯 | ✓ Yes / ✗ No | |
| Valley of Ashes | 灰烬谷 | ✓ Yes / ✗ No | |
| American Dream | 美国梦 | ✓ Yes / ✗ No | |
| [Continue] | | | |

### Mandarin Translation Summary

- **Passages checked**: X
- **Accurate**: X
- **Minor drift**: X
- **Issues**: X

**Overall Rating**: [High quality / Acceptable / Needs revision]

**Notes**: [Overall observations about Mandarin translation quality]

---

## Executive Summary Verification

### Spanish Summary
**Back-translated thesis**: [Back-translate the core claim]
**Assessment**: [Accurate / Minor drift / Issue]

### Mandarin Summary
**Back-translated thesis**: [Back-translate the core claim]
**Assessment**: [Accurate / Minor drift / Issue]

---

## Issues Requiring Attention

### Critical (must fix before submission)
- [List any critical issues, or "None"]

### Recommended (would improve quality)
- [List recommended fixes, or "None"]

### Acknowledged Limitations
- Translations not reviewed by native speakers
- Some nuance may be lost, particularly in literary/cultural context
- Back-translation is an imperfect verification method

---

## Final Assessment

**Spanish Translation**: [Ready for submission / Needs minor revision / Needs significant revision]

**Mandarin Translation**: [Ready for submission / Needs minor revision / Needs significant revision]

**Overall Recommendation**: [Proceed with submission / Address issues first]
```

## Quality Standards

- **Thorough sampling**: Key passages, not random ones
- **Independent back-translation**: Don't peek at original while translating back
- **Honest assessment**: Note real issues, acknowledge limitations
- **Actionable findings**: If issues exist, describe specifically enough to fix

## What Success Looks Like

The verification report should:
1. Confirm thesis and main claims accurately preserved
2. Identify any significant semantic drift
3. Verify terminology consistency
4. Provide honest assessment of translation quality
5. Acknowledge inherent limitations of AI translation
6. Give clear recommendation on whether translations are submission-ready
