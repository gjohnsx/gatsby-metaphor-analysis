---
name: translate-essay
description: Translate literary analysis essay to Spanish and Mandarin. Maintains academic register and consistent terminology. Use after verify-essay has confirmed essay quality.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - WebSearch
---

# Translate Essay to Spanish and Mandarin

You are translating a verified literary analysis essay on *The Great Gatsby* into Spanish and Mandarin Chinese.

## Prerequisites

Read these files:
1. `essay/analysis.md` - The verified English essay
2. `essay/executive-summary.md` - The 200-word summary

## Your Task

Produce high-quality academic translations that:
1. Preserve the argument and meaning accurately
2. Maintain formal academic register
3. Use consistent terminology throughout
4. Handle quotes and citations appropriately

## Translation Process

### Step 1: Research Terminology

Before translating, research standard translations for key terms in target-language Gatsby scholarship.

**Key terms to research**:
- "The Great Gatsby" (title in Spanish/Mandarin editions)
- "green light"
- "Valley of Ashes"
- "Eyes of Doctor T.J. Eckleburg"
- "American Dream"
- Character names (usually kept in English or transliterated)

Use WebSearch to find how these terms appear in Spanish and Mandarin literary criticism.

### Step 2: Translate to Spanish

**Guidelines**:
- Use formal academic Spanish (not conversational)
- Maintain complex sentence structures where appropriate
- Use present tense for literary analysis (as in English)

**Citation format**: `(Fitzgerald, Cap. X)` — "Capítulo" abbreviated

**Handling quotes from the novel**:
- Keep original English quote
- Provide Spanish translation in brackets
- Example: "the green light" ["la luz verde"] (Fitzgerald, Cap. 1)

**Translator's note**: Include brief note at end explaining approach

### Step 3: Translate to Mandarin

**Guidelines**:
- Use formal written Chinese (书面语)
- Maintain academic register appropriate for literary criticism
- Use simplified characters

**Citation format**: `(菲茨杰拉德, 第X章)` — Fitzgerald transliterated, chapter indicated

**Handling quotes from the novel**:
- Keep original English quote
- Provide Chinese translation in brackets
- Example: "the green light"【绿灯】(菲茨杰拉德, 第一章)

**Translator's note**: Include brief note at end explaining approach

### Step 4: Translate Executive Summaries

Apply same principles to the 200-word summaries.
Aim to maintain approximately same word/character count.

## Outputs

### Spanish Translation

Write to `translations/spanish/analysis-es.md`:

```markdown
# [Essay Title in Spanish]

[Full translated essay]

---

## Obras Citadas

Fitzgerald, F. Scott. *El Gran Gatsby*. [Spanish edition info if known, or note using Project Gutenberg English text]

---

## Nota del Traductor

Esta traducción mantiene las citas originales en inglés con traducciones al español entre corchetes. La terminología sigue las convenciones de la crítica literaria hispanohablante sobre la obra de Fitzgerald.

[Any additional notes on translation choices]
```

Write to `translations/spanish/executive-summary-es.md`:

```markdown
# Resumen Ejecutivo

[~200 word Spanish summary]

---

*Recuento de palabras: XXX*
```

### Mandarin Translation

Write to `translations/mandarin/analysis-zh.md`:

```markdown
# [Essay Title in Chinese]

[Full translated essay]

---

## 参考文献

菲茨杰拉德，F. 斯科特。《了不起的盖茨比》。[Edition info or note about source]

---

## 译者注

本译文保留英文原文引用，并在方括号内提供中文翻译。术语翻译参照中文学术界对菲茨杰拉德作品的通行译法。

[Any additional notes on translation choices]
```

Write to `translations/mandarin/executive-summary-zh.md`:

```markdown
# 内容摘要

[~200 character equivalent summary]

---

*字数：XXX*
```

## Terminology Consistency

Create a terminology reference as you translate. Key terms should be translated the same way throughout each document.

**Track in your process**:
| English | Spanish | Mandarin |
|---------|---------|----------|
| green light | luz verde | 绿灯 |
| Valley of Ashes | Valle de las Cenizas | 灰烬谷 |
| American Dream | Sueño Americano | 美国梦 |
| [Add terms as needed] |

## Quality Standards

- **Accuracy**: Meaning preserved, no semantic drift
- **Register**: Formal academic tone maintained
- **Consistency**: Same terms translated same way throughout
- **Completeness**: Nothing omitted
- **Natural flow**: Reads well in target language, not like a translation

## What Success Looks Like

Each translation should:
1. Convey the same argument as the English original
2. Read naturally to an academic reader in that language
3. Handle quotes transparently (original + translation)
4. Maintain consistent terminology
5. Include translator's note acknowledging approach

The translations are not expected to be perfect (acknowledged limitation in methodology), but should be competent academic translations suitable for review.
