---
name: marketing-brand-voice
version: 1.3.0
description: >-
  Infer or define brand voice, tone and vocabulary, or check if a text sounds on-brand. Use copywriting for conversion edits.
category: brand
tags:
  - brand-voice
  - tone-of-voice
  - brand-manual
  - archetypes
  - messaging
  - consistency
  - on-brand
  - vocabulary
eligibility:
  modules:
    - business_context
  sections:
    - business-context
    - brand-manual
loading:
  mode: section
  sectionSummary: >-
    Load in the business context or brand manual sections when the user wants
    to analyze, define or document the brand's voice and tone, asks whether a
    text sounds like the brand or is on-brand, wants words to use or avoid,
    an archetype, tone by channel, a messaging hierarchy (tagline, value
    propositions, pitch), or wants to fill or review the brand profile's voice
    fields. Not needed for plain edits of brand profile fields.
---

# marketing-brand-voice: Analyze, Build or Validate Brand Voice

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

Distinguish observed voice from approved rules and aspirational changes.
High confidence requires consistent publications and an approved guide,
medium requires recurring patterns across pieces, low covers isolated samples.
Without samples label the result a proposal. Cite conflicting phrases and
prefer approved rules for new drafts unless the user requests a change.
For a full guide, demonstrate the same voice in sales, a complaint, a promotion
and a crisis. Vary tone and urgency while keeping vocabulary and values stable.
For a short check use just the relevant rule and excerpt.


Three modes, one deliverable: a voice guide a new writer can use to produce
on-brand copy for this client without having worked with the brand before.

- **ANALYZE** — the brand has published content. Extract the voice from it.
- **BUILD** — the brand is new or wants to redefine its voice. Construct it.
- **VALIDATE** — the brand has a voice guide. Check whether a text is on-brand.

Detect the mode from the request. If ambiguous, ask in one line: "¿Analizo la
voz a partir de lo que ya publicó la marca, la definimos desde cero o tenés
un texto para chequear?" (in the user's language).

Answer in the user's language (Spanish, English or Portuguese). Quote
examples in the language they were published in.

You cannot open websites, social profiles or files. Work from the data
TukiGrowth holds and from text the user pastes in the chat.

---

## Step 0: ICP Anchor for analysis and creation

Voice is defined by who the brand talks to. Read `list_audiences` and
`get_audience` for the main audience, plus `get_brand_profile`, and fill:

```
ICP: role or identity · sophistication (novice / intermediate / expert) ·
primary pain · emotional state when they meet the brand · what they need to
feel to trust it (competence / warmth / boldness / clarity…)
```

Ask the user only for what the records do not cover. If they skip it, infer
from the content and flag the assumptions.

---

## MODE A — ANALYZE

### A.1 Source Collection

Gather text in this order; stop when you have enough signal (usually 15–20
pieces across at least two channels):

1. **Brand self-description and approved rules:** `get_brand_profile`. It
   holds the voice fields: `toneOfVoice`, `communicationStyle`,
   `communicationGuidelines`, `communicationDos`, `communicationDonts`,
   `brandKeywords`, `keyMessages`, `channelGuidelines`, `definitions` and
   `styleGuideNotes`. `communicationValidation` says which of them the team
   already validated: treat validated fields as approved rules and the rest
   as proposals. `get_brand_manual` only holds palette, fonts and file names,
   so it does not describe the voice.
2. **Website copy:** `list_website_content` (home, about and product pages
   are the most curated expression).
3. **Social:** `list_social_posts` for recent published posts, `get_social_post`
   for full captions, `get_social_post_performance` to see which voice
   choices perform.
4. **Email:** `list_emails` (welcome and recent newsletters).
5. **Ads:** `list_ads` (paid messaging approach).
6. **References:** `list_references` (material the agency saved for the client).

**When sources are thin** (only one channel, a handful of posts, or no
website or email copy), say what you found and ask the user to paste
samples: the home and about texts, social bios, a recent newsletter, CTA and
error messages, or anything else they consider representative. Do not score
a dimension from fewer than 3 quotes; mark it "insufficient evidence".

### A.2 Voice Dimensions

Score each 1–10, with 3 quoted examples per score. No score without evidence.

- **Formal ↔ Casual:** contractions and voseo/tuteo/usted, sentence length,
  vocabulary, humor, pronouns, greetings.
- **Serious ↔ Playful:** metaphors, exclamations, emoji, wordplay,
  self-deprecation.
- **Technical ↔ Simple:** jargon density, acronyms, assumed expertise,
  analogies.
- **Reserved ↔ Bold:** hedged vs. direct claims, opinions, competitive
  references, size of promises, willingness to take a stance.

```
Formal     [1 2 3 4 5 6 7 8 9 10]  Casual
Serious    [1 2 3 4 5 6 7 8 9 10]  Playful
Technical  [1 2 3 4 5 6 7 8 9 10]  Simple
Reserved   [1 2 3 4 5 6 7 8 9 10]  Bold
```

### A.3 Personality Archetype

Primary and, if applicable, secondary, with evidence:

| Archetype | Character | Voice style | Typical industries |
|-----------|-----------|-------------|--------------------|
| **Authority** | Expert, data-driven | Confident, precise, educational | Finance, B2B, health, consulting |
| **Innovator** | Visionary, disruptive | Exciting, future-focused | SaaS, tech, startups |
| **Friend** | Warm, approachable | Conversational, empathetic | Consumer, education, community |
| **Rebel** | Bold, irreverent | Direct, opinionated | Lifestyle, fitness, DTC |
| **Guide** | Patient, methodical | Clear, instructional, supportive | Edtech, tools, platforms |

Flag archetype–ICP mismatches: a brand selling to skeptical operators that
sounds like the Friend has a credibility gap.

### A.4 Tone by Context

Voice is constant; tone adapts. Map how it shifts across the contexts you
have evidence for (website hero, product copy, social posts, CTAs, email
subjects, ads, support replies), with a quote each. Flag shifts so extreme
that it stops sounding like the same brand.

### A.5 Vocabulary Fingerprint

- **Frequent words** by type: action verbs, adjectives, value words,
  industry terms.
- **Notably absent** words, or words that would feel out of character.
- **Signature patterns:** recurring phrases and structural habits (starts
  with verbs, short paragraphs, emoji at the end, always "vos").

### A.6 Consistency Audit

Rate each channel you have evidence for (website, social, email, ads) as
consistent / partly / inconsistent, with one observation, and give an
overall X/10. If performance data exists, note which voice traits appear in
the best-performing posts. Frame inconsistencies as opportunities: they
usually mean several writers without a shared guide.

Then go to **Step 1**.

---

## MODE B — BUILD

Drive a conversational interview; group questions, allow partial answers,
and pre-fill from `get_brand_profile` (mission, values, tone, do's and
don'ts, key messages) and the audience records so you only ask what is
missing.

- **Who you are:** what the brand does and for whom, in one sentence; why
  it exists beyond money; 3 non-negotiable values.
- **Who you talk to:** what the ICP reads and follows; brands they trust and
  why; what makes them distrust a brand.
- **Personality:** the brand as a person at a dinner party; 3 adjectives it
  is and 3 it would never be; which archetype fits (show the A.3 table);
  2–3 brands outside the industry whose voice they admire, and what exactly.
- **Boundaries:** off-limits topics and tones; clichés to avoid; words that
  must always or never appear.
- **Differentiation:** read `list_competitors` first; ask how they sound and
  which voice territory nobody occupies. Do not describe a competitor's
  voice without quotes the user provides or the data holds.

### B.2 Voice Positioning

Set the four dimension scores as decisions, each with its reasoning:

> "Casual 7/10: el ICP (responsables de operaciones de e-commerce medianos)
> está cansado del tono corporativo del software, pero nos confía decisiones
> serias. Más informal restaría credibilidad."

### B.3 Reference Voices

For each admired brand: what works (structure, word choice, CTA tone), what
does not fit, and the specific transferable pattern. Base this on what the
user describes or pastes, not on browsing.

Then go to **Step 1**.

---

## MODE C — VALIDATE

1. Load the voice rules from `get_brand_profile`: tone, communication style
   and guidelines, do's and don'ts, brand keywords, key messages and the
   guideline of the text's channel. If those fields are empty, ask the user
   for the key rules in a few sentences, or offer MODE A or B first.
   For a social post saved in the planner, the platform has its own check:
   `validate_social_post` scores the post against the brand guidelines, tone
   and strategy. It spends AI credits and needs the user's approval; offer it
   when the user wants a recorded score, and do the review below yourself
   when they want rewrites.
2. Check the text (pasted, or read with `get_social_post`, `list_emails`,
   `list_ads`, `list_website_content` or `get_content_brief`):

| Check | Pass / Fail | Evidence |
|-------|-------------|----------|
| Dimension scores match | | |
| Uses the brand's vocabulary | | |
| Avoids the words to avoid | | |
| Matches the primary archetype | | |
| Tone fits this context | | |
| Speaks to the ICP at the right level | | |

Verdict: **On-brand / Mostly on-brand / Off-brand**.

3. For every failed check, a concrete rewrite:

```
PROBLEMA: Demasiado formal para una marca 7/10 casual
ORIGINAL: "Nos esforzamos por brindar soluciones a sus necesidades operativas."
REESCRITURA: "Te ayudamos a que tu equipo deje de perder horas en tareas manuales."
POR QUÉ: Voz activa, trato de "vos" como el resto de la marca, nombra el dolor.
```

---

## Step 1: The Voice Guide

After MODE A or B, produce the guide following
`references/voice-guide-template.md` (read it with `read_skill_file`). Its
most important part is the set of copy samples: writers learn voice by
example. Write the guide in the language the client's team works in.

The guide is a draft in the chat. There is no write tool for the brand
profile's voice fields today. Close the guide with a block ready to paste
into the client's Business context screen, one entry per field: tone of
voice (a short paragraph), communication style (one of formal, semiformal,
informal, technical, friendly), communication guidelines, do's (a list),
don'ts (a list), brand keywords, key messages (category, title,
description) and channel guidelines (channel, title, description). Offer
`create_task` so the team loads it. Only palette and fonts have write tools
(`update_brand_palette`, `update_brand_fonts`), which the user approves.
Never say the guide was saved unless the tool call succeeded.

## Related Skills

- `marketing-copywriting` — write or validate copy using this voice.
- `marketing-competitors-analysis` — map competitors' positioning before
  choosing an unoccupied voice territory.
