# MIP Research Notes: The Great Gatsby

## Overview

This document establishes the theoretical framework and methodology for applying the Metaphor Identification Procedure (MIP) to F. Scott Fitzgerald's *The Great Gatsby* (1925). The analysis draws on Conceptual Metaphor Theory (CMT) as developed by Lakoff and Johnson (1980) and refined through the MIPVU protocol (Steen et al., 2010).

---

## 1. Theoretical Foundation

### Conceptual Metaphor Theory (CMT)

CMT posits that metaphor is not merely a linguistic device but a fundamental cognitive mechanism through which humans understand abstract concepts in terms of more concrete, embodied experience. A conceptual metaphor consists of:

- **Source Domain**: The concrete, typically sensorimotor domain from which we draw understanding
- **Target Domain**: The abstract domain we seek to understand
- **Mapping**: The systematic correspondences between source and target

For example, in LIFE IS A JOURNEY, the source domain (JOURNEY) provides structure for understanding the target domain (LIFE): we speak of "life paths," "crossroads," "going places," and "dead ends."

### The Metaphor Identification Procedure (MIP/MIPVU)

The MIP protocol (Pragglejaz Group, 2007) and its extended version MIPVU (Steen et al., 2010) provide systematic criteria for identifying metaphorical language:

1. **Read the entire text** to establish general understanding
2. **Determine lexical units** (words or phrases as units of analysis)
3. For each lexical unit, establish:
   - **Contextual meaning**: What the word means in this specific context
   - **Basic meaning**: The more concrete, bodily, or historically older meaning
4. **Compare meanings**: If contextual meaning differs from basic meaning but can be understood through comparison, the unit is metaphorical

### MIPVU Classifications

- **Indirect metaphor**: Contextual meaning contrasts with but is related to basic meaning (most common)
- **Direct metaphor**: Explicit comparison using simile markers ("like," "as")
- **Implicit metaphor**: Metaphor conveyed through substitution, ellipsis, or deixis

---

## 2. Seed CMT Systems for Gatsby

Based on scholarly analysis and initial reading, four major conceptual metaphor systems structure *The Great Gatsby*:

### 2.1 DESIRE IS LIGHT

**Core mappings**:
- Light/brightness → hope, aspiration, attraction
- Darkness/dimness → disillusionment, moral corruption, loss
- Distance of light → unattainability of desire

**Key manifestations**:
- The green light at the end of Daisy's dock
- Gatsby's parties "lit like a Christmas tree"
- The contrast between West Egg's "raw vigor" and East Egg's established glow
- Nick's observation of light across the bay

**Thematic function**: This system structures Gatsby's romantic idealism. The green light embodies the American Dream's promise while its distance and ultimate extinguishing signal the impossibility of recapturing the past.

### 2.2 MORAL DECAY IS PHYSICAL WASTE

**Core mappings**:
- Ash/waste → moral corruption, spiritual emptiness
- Valley of ashes → space of moral desolation
- Dust/dirt → ethical contamination
- Decay/rotting → degradation of values

**Key manifestations**:
- The valley of ashes between West Egg and New York
- The eyes of Doctor T.J. Eckleburg watching over waste
- Dust settling on Gatsby's unused books
- The "foul dust" that "floated in the wake of his dreams"

**Thematic function**: This system maps the social and moral costs of wealth accumulation onto physical waste. The geographical positioning of the valley between the Eggs and Manhattan literalizes the hidden costs of conspicuous consumption.

### 2.3 TIME IS SPACE/MOTION

**Core mappings**:
- Past → behind, receding
- Future → ahead, approaching
- Memory → physical location one can return to
- Present moment → point of passage

**Key manifestations**:
- "Can't repeat the past? Why of course you can!"
- Being "borne back ceaselessly into the past"
- Gatsby's attempt to "turn back the clock"
- The "fresh, green breast of the new world"

**Thematic function**: Fitzgerald exploits and subverts this conventional metaphor. Gatsby's tragedy lies in his literalization of TIME IS SPACE--his belief that one can physically return to a temporal location.

### 2.4 WEALTH IS DISPLAY/PERFORMANCE

**Core mappings**:
- Wealth → visible spectacle
- Social status → theatrical role
- Consumption → audience appreciation
- Authenticity → backstage reality

**Key manifestations**:
- Gatsby's parties as elaborate performances
- The "shirts like bricks" display
- Gatsby's "elaborate formality of speech"
- The contrast between Gatsby's public persona and private self

**Thematic function**: This system exposes the performative nature of class in America. Gatsby's wealth is "new" precisely because it must be displayed, while old money maintains its status through the performance of not needing to perform.

---

## 3. MIP Annotation Guidelines

### Procedure for Each Chapter

1. **First reading**: Read the entire chapter for narrative comprehension
2. **Second reading**: Identify candidate metaphorical expressions
3. **MIP analysis**: For each candidate:
   - Quote the exact text (with paragraph location)
   - Identify the lexical unit
   - Determine contextual meaning
   - Determine basic meaning
   - Decide if metaphorical (contextual differs from basic but is understandable through it)
   - Classify MIPVU type
   - Map source and target domains
   - Note thematic function

### Selection Criteria

Annotators should identify **8-15 significant metaphors per chapter** that:
- Contribute to one of the four seed CMT systems
- Reveal character psychology or motivation
- Structure the novel's thematic concerns
- Demonstrate Fitzgerald's stylistic virtuosity

### Exclusions

- Conventional "dead" metaphors that carry no thematic weight
- Purely grammatical metaphors (e.g., "foot of the mountain" when literal geography)
- Similes and metaphors that merely ornament without thematic function

---

## 4. Historical and Cultural Context

### The Jazz Age (1919-1929)

*The Great Gatsby* was published in 1925, at the height of the Jazz Age. Key contextual factors:

- **Prohibition** (1920-1933): Created conditions for bootlegging empires like Gatsby's
- **Post-WWI disillusionment**: The "lost generation" questioning pre-war values
- **Economic boom**: Rapid wealth creation and conspicuous consumption
- **Social mobility**: Tension between "old money" and "new money"
- **The American Dream**: Still potent but increasingly questioned

### Fitzgerald's Position

Fitzgerald occupied a liminal position: simultaneously celebrating and critiquing the age. His metaphorical language reflects this ambivalence--gorgeous surfaces that reveal corruption underneath.

---

## 5. Scholarly Context

### Key Sources

1. **Lakoff, G., & Johnson, M. (1980)**. *Metaphors We Live By*. University of Chicago Press.
   - Foundational CMT text establishing that metaphor is cognitive, not merely linguistic

2. **Steen, G., et al. (2010)**. *A Method for Linguistic Metaphor Identification*. John Benjamins.
   - MIPVU protocol for systematic metaphor identification

3. **Lehan, R. (1990)**. *The Great Gatsby: The Limits of Wonder*. Twayne Publishers.
   - Detailed analysis of Gatsby's imagery and symbolic structures

4. **Bruccoli, M. J. (1985)**. *New Essays on The Great Gatsby*. Cambridge University Press.
   - Collection including analyses of Fitzgerald's style and imagery

5. **Berman, R. (1994)**. *The Great Gatsby and Modern Times*. University of Illinois Press.
   - Contextualizes novel within 1920s cultural and economic conditions

### Critical Observations

Scholars have noted:
- The novel's "poetic prose" style depends heavily on metaphorical density
- Light/dark imagery structures the entire narrative arc
- The valley of ashes functions as both literal setting and extended metaphor
- Time/space conflations reflect modernist concerns with memory and perception
- Fitzgerald's metaphors often operate on multiple levels simultaneously

---

## 6. Annotation Output Schema

Each chapter annotation should produce a JSON file with the following structure:

```json
{
  "chapter": 1,
  "total_metaphors": 12,
  "annotations": [
    {
      "id": "ch1-001",
      "location": {
        "chapter": 1,
        "paragraph": 5,
        "quote": "the exact quoted text containing the metaphor"
      },
      "lexical_unit": "the specific metaphorical word or phrase",
      "contextual_meaning": "what this means in the passage context",
      "basic_meaning": "the concrete, bodily, or historically older meaning",
      "mip_decision": true,
      "mipvu_type": "indirect|direct|implicit",
      "source_domain": "SOURCE IN CAPITALS",
      "target_domain": "TARGET IN CAPITALS",
      "cmt_mapping": "TARGET IS SOURCE",
      "function": ["theme", "characterization", "setting", "narrative"]
    }
  ]
}
```

---

## 7. Success Criteria

Phase 1 (Research) is complete when this document contains:
- [x] Theoretical foundation (CMT/MIP)
- [x] Four seed CMT systems with core mappings
- [x] MIP procedure steps for annotators
- [x] Historical/cultural context
- [x] Scholarly references
- [x] Annotation guidelines (8-15 metaphors per chapter)
- [x] JSON output schema

---

*Document prepared for MIP Pipeline Phase 1*
*Next phase: Parallel annotation of chapters 1-9*
