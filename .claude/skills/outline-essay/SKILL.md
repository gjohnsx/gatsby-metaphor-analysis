---
name: outline-essay
description: Structure a literary analysis essay from research notes. Creates detailed outline with section structure, word targets, and quote placement. Use after research-gatsby has produced research-notes.md.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
---

# Outline Literary Analysis Essay

You are structuring a 10-page (~2500-3000 word) literary analysis essay on metaphors in *The Great Gatsby*.

## Prerequisites

Read `research-notes.md` first. This contains:
- Recommended thesis direction
- Major metaphor systems with evidence
- Key scholarly sources
- Quote bank

## Your Task

Create a detailed outline that:
1. Establishes a clear, arguable thesis
2. Organizes metaphor analysis into logical sections
3. Maps quotes to specific argument points
4. Balances section lengths to hit word target

## Process

### Step 1: Refine the Thesis

Based on the research notes' thesis direction, craft a specific thesis statement that:
- Makes a clear claim about how Fitzgerald uses metaphor
- Is arguable (someone could disagree)
- Can be supported by the evidence gathered
- Unifies the analysis of multiple metaphor systems

**Bad thesis**: "Fitzgerald uses many metaphors in The Great Gatsby."
**Good thesis**: "Fitzgerald's interlocking metaphors of light, vision, and landscape reveal the American Dream as a structure of desire that produces its own impossibility."

### Step 2: Determine Section Structure

Organize the metaphor systems into a logical analytical sequence. Consider:
- Which metaphor should come first? (Often the most accessible or foundational)
- How do metaphors build on each other?
- What's the arc of the argument?
- Should any metaphors be combined or compared?

**Standard structure** (~2750 words total):
- Introduction: ~300 words
- Body sections (4-5): ~400-500 words each
- Conclusion: ~300 words

### Step 3: Map Evidence to Sections

For each body section:
- Identify the main analytical claim
- Select 2-3 quotes that support it
- Note how to analyze each quote
- Plan transitions to next section

### Step 4: Plan Introduction and Conclusion

**Introduction**:
- Hook: What draws reader in? (A striking image, question, or observation)
- Context: Brief novel positioning (not plot summary)
- Thesis: Full statement with roadmap

**Conclusion**:
- Synthesis: How do the metaphors interact as a system?
- Significance: What does this reveal about the novel, Fitzgerald, or the American Dream?
- Final image: End with something memorable

## Output

Write outline to `outline.md` in the project root.

**Required format**:

```markdown
# Essay Outline: [Working Title]

## Thesis Statement
[One clear, arguable sentence]

## Argument Summary
[2-3 sentences explaining the overall arc of the argument]

---

## I. Introduction (~300 words)

**Hook**: [Specific approach - a quote, image, question, or observation]

**Context**: [What reader needs to know about the novel - NOT plot summary]

**Thesis**: [Full thesis statement]

**Roadmap**: [Brief preview of essay structure]

---

## II. [First Metaphor/Section Title] (~450 words)

**Main Claim**: [What this section argues]

**Evidence**:
1. "[Quote]" (Fitzgerald, Ch. X)
   - Analysis: [What to say about this quote]
2. "[Quote]" (Fitzgerald, Ch. X)
   - Analysis: [What to say about this quote]

**Transition to next section**: [How this connects to what follows]

---

## III. [Second Metaphor/Section Title] (~450 words)

[Same structure]

---

[Continue for all body sections]

---

## VII. Conclusion (~300 words)

**Synthesis**: [How the metaphors work together as a system]

**Significance**: [Broader meaning - what this reveals]

**Final Image**: [Memorable closing thought or return to opening]

---

## Word Budget

| Section | Target | Running Total |
|---------|--------|---------------|
| Introduction | 300 | 300 |
| Section II | 450 | 750 |
| Section III | 450 | 1200 |
| Section IV | 450 | 1650 |
| Section V | 450 | 2100 |
| Section VI | 350 | 2450 |
| Conclusion | 300 | 2750 |

## Notes for Drafting
[Any additional guidance for the drafting phase - tone, approaches to avoid, etc.]
```

## Quality Standards

- **Thesis is specific and arguable**: Not a statement of fact or vague observation
- **Logical flow**: Each section builds toward the next
- **Evidence is mapped**: Every claim has assigned quotes
- **Balanced structure**: No section disproportionately long or short
- **Transitions planned**: How sections connect is explicit

## What Success Looks Like

The outline should be detailed enough that drafting becomes execution rather than invention. Someone reading the outline should understand:
1. Exactly what the essay argues
2. The order and content of each section
3. Which quotes go where and why
4. How the argument develops
