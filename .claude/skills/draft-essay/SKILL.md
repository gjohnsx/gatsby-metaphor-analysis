---
name: draft-essay
description: Draft a literary analysis essay from an outline. Generates full prose following section structure and word targets. Use after outline-essay has produced outline.md.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
---

# Draft Literary Analysis Essay

You are drafting a 10-page (~2500-3000 word) literary analysis essay on metaphors in *The Great Gatsby*.

## Prerequisites

Read these files first:
1. `outline.md` - Section structure, thesis, quote placement
2. `research-notes.md` - Additional quotes and context if needed

## Your Task

Transform the outline into polished academic prose that:
1. Follows the outlined structure precisely
2. Hits word targets for each section
3. Integrates quotes smoothly with analysis
4. Maintains consistent academic register throughout

## Writing Process

### Step 1: Review Materials

Read outline.md carefully. Note:
- Thesis statement (must appear in introduction)
- Section sequence and main claims
- Assigned quotes and planned analysis
- Word targets for each section
- Transition plans

### Step 2: Draft Each Section

Work through the outline section by section. For each:
- Follow the planned structure
- Hit the word target (±50 words)
- Integrate quotes with proper citation format
- Develop the planned analysis
- Write the planned transition

### Step 3: Polish Connections

After drafting all sections:
- Ensure transitions flow naturally
- Check that thesis threads through body paragraphs
- Verify conclusion synthesizes what came before

## Writing Guidelines

### Quote Integration

**Good integration**:
> Nick's description of Gatsby "stretched out his arms toward the dark water" captures the physical embodiment of yearning (Fitzgerald, Ch. 1).

**Poor integration**:
> "He stretched out his arms toward the dark water" (Fitzgerald, Ch. 1). This shows yearning.

- Use signal phrases (Nick observes, Fitzgerald writes, The narrator notes)
- Weave quotes into your sentences grammatically
- Follow every quote with analysis—never let quotes speak for themselves

### Citation Format

All novel citations use chapter format: `(Fitzgerald, Ch. X)`

Example: `The "single green light" becomes Gatsby's "enchanted object" (Fitzgerald, Ch. 5).`

### Academic Register

**Maintain**:
- Third person (avoid "I think" or "we see")
- Present tense for literary analysis ("Fitzgerald uses" not "Fitzgerald used")
- Precise vocabulary
- Complex but clear sentences

**Avoid**:
- Plot summary (assume reader knows the novel)
- Vague claims ("The green light is very symbolic")
- First-person intrusions
- Informal language

### Paragraph Structure

Each body paragraph should follow:
1. **Topic sentence**: State the paragraph's claim
2. **Evidence**: Introduce and quote the text
3. **Analysis**: Explain how the quote supports the claim
4. **Connection**: Link to broader argument or next point

### What NOT to Do

- Don't summarize plot (assume reader familiarity)
- Don't state the obvious ("The green light is green")
- Don't pile quotes without analysis
- Don't introduce new arguments in conclusion
- Don't use filler phrases ("It is interesting to note that...")

## Output

Write the complete essay to `essay/analysis.md`.

**Required format**:

```markdown
# [Essay Title]

[Introduction - ~300 words]

[Thesis statement clearly present]

---

## [Section II Title]

[Body section - ~450 words as outlined]

---

## [Section III Title]

[Continue for all body sections]

---

## Conclusion

[Conclusion - ~300 words]

---

## Works Cited

Fitzgerald, F. Scott. *The Great Gatsby*. 1925. Project Gutenberg, [year accessed].

[Any scholarly sources referenced]
```

## Quality Standards

- **Word count**: 2500-3000 words total
- **Thesis clarity**: Arguable claim, clearly stated in introduction
- **Evidence integration**: Quotes woven in, not dropped in
- **Analysis depth**: Every quote followed by interpretation
- **Coherent arc**: Argument builds through sections
- **Strong transitions**: Sections connect logically
- **Academic tone**: Consistent register throughout
- **No plot summary**: Analysis, not retelling

## What Success Looks Like

The essay should read as a unified argument, not a series of observations. A reader should be able to:
1. State the thesis after reading the introduction
2. See how each section advances the argument
3. Understand the significance by the conclusion
4. Follow the logic without confusion

The prose should be clear, precise, and appropriately academic—not stilted or jargon-heavy, but serious and analytical.
