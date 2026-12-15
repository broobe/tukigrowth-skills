---
name: marketing-copywriting
version: 1.3.0
description: >-
  Write or improve ads, posts, email, landing pages and CTAs for clarity or conversion. Use brand-voice for tone-only reviews.
category: content
tags:
  - copywriting
  - copy
  - headlines
  - cta
  - ads
  - email
  - social-posts
  - landing-page
  - awareness-stage
  - messaging
loading:
  mode: on_demand
eligibility:
  modules:
    - content_briefs
    - planning_rrss
    - planning_website
    - ads
    - email
---

# marketing-copywriting: Validate or Generate Marketing Copy

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

For campaign variants, vary the persuasion mechanism (pain, benefit,
verified proof), keeping audience, placement and offer fixed for a test.
Map each angle to a hypothesis and a measurable outcome. Pick one common
primary metric for comparisons. Omit commentary if asked for copy alone.
Use comparable prior creatives and performance to suggest an angle.
Differences in spend, audience or timing can explain apparent winners.
Never fabricate urgency, discounts, statistics or endorsements. Replace
unsupported proof with a demonstrable benefit or request the missing fact.
For a controlled test design, use marketing-strategies if available.


Two modes, same strategic foundation.

- **VALIDATE** — the user pastes copy, or points to a post, ad, email or brief
  of the client. Analyze, score and rewrite.
- **GENERATE** — the user needs copy from scratch. Build the brief from the
  client's data and produce it.

Detect the mode from the request. If ambiguous, ask in one line: "¿Tenés un
copy para revisar o lo escribo desde cero?" (in the user's language).

Always answer in the user's language (Spanish, English or Portuguese). Write
the copy itself in the language of the client's audience; if it is unclear,
ask.

---

## Step 1: Build the Brief From the Client's Data

Read before asking. The assistant already works on one client; most of the
brief is in TukiGrowth.

| Brief field | Where to read it |
|-------------|------------------|
| Brand voice, do's and don'ts, key messages, channel guidelines | `get_brand_profile` |
| ICP, sophistication, their language | `list_audiences` → `get_audience` |
| Primary pain, underlying fear | `list_pain_points`, the audience record |
| Differentiator, overused angles | `get_brand_profile`, `list_competitors` |
| Objective the copy serves | `get_strategy` |
| The asset to validate or write for | `get_content_brief`, `get_social_post`, `list_ads`, `list_emails`, `list_website_content` |
| What already worked | `get_social_post_performance`, `get_social_analytics_summary` |
| Search wording (ads, web) | `list_keywords`, `list_search_terms` |

Read only what the request needs: a single CTA does not need the full table.
Then ask only for what the data cannot answer, usually:

- **Desired action:** what should the reader do next?
- **Traffic source:** cold, warm or retargeting (shapes tone and assumed knowledge).
- **Awareness stage** (Eugene Schwartz), if you cannot infer it:
  1. **Unaware** — does not know they have the problem
  2. **Problem aware** — knows the problem, not the solutions
  3. **Solution aware** — knows solutions exist, not this brand
  4. **Product aware** — knows the brand, has not committed
  5. **Most aware** — ready to act; needs a reason and risk reversal

The stage changes the whole approach: unaware means educate first; most aware
means a direct offer with friction removed.

If the user wants to skip questions, proceed and list the assumptions at the
top of the output. If the brand profile has no tone, do's or don'ts, say so
and suggest the `marketing-brand-voice` skill for defining them.

---

## Step 2: Natural Writing Guardrails

Copy must sound like a skilled human wrote it for this exact reader. Default
tone: natural, specific, direct; never more dramatic than the context
supports. Unless the brief asks for a punchy or manifesto tone, avoid:

- **Negative parallelisms:** "No es tu CRM. Es tu proceso."
- **Rule of three abuse:** "Simple, potente y escalable."
- **Formulaic contrast hooks:** "Dejá de perseguir leads. Empezá a cerrar."
- **False ranges:** "De la estrategia a la ejecución, todo cubierto."
- **Superficial significance:** "Una solución que revoluciona…"
- **Vague attribution:** "Los expertos coinciden en que…" — name the source or cut it.
- **Promotional puffery:** "innovador", "robusto", "potenciá", "desbloqueá".
- **Filler transitions:** "Además", "Asimismo", "Cabe destacar", "En el mundo actual".

Weak/better pairs for each pattern are in `references/natural-writing.md`
(read it with `read_skill_file` when rewriting copy that falls into these
patterns).

Prefer: the reader's actual situation over dramatized pain; concrete nouns,
numbers, constraints and tradeoffs; the same word for the same concept;
sentences someone could say out loud; specifics as the persuasion.

**Self-check before the final output.** Revise if any answer is yes:
- Several vague words in one paragraph ("seamless", "potente", "transformar")?
- Three adjectives, benefits or abstract nouns stacked for rhythm?
- "No X, sino Y", "más que X", "dejá X, empezá Y" without a strategic reason?
- Importance claimed without showing the concrete customer impact?
- A pain that could apply to almost any company?
- A claim that needs a number, source, quote or product detail?
- A filler opening or synonym drift that fogs the offer?
- Would a strong marketer say this out loud?

---

## MODE A — VALIDATE

**A.1 Score six dimensions (0–10 each):**

| Dimension | What it measures |
|-----------|------------------|
| **Clarity** | Would a 12-year-old understand what this does and for whom? |
| **Persuasion** | Does it move toward action and handle objections? |
| **Specificity** | Concrete numbers, outcomes, timeframes vs. vague claims? |
| **Emotion** | Connects with real pain, fear, desire or aspiration? |
| **Action** | CTA clear, low-friction, well placed? |
| **Alignment** | Matches ICP, awareness stage, traffic source and brand voice? |

Total X/60, converted to 0–100 (× 1.67).

**A.2 Value proposition check.** Flag what is missing or weak: who it is for
(a specific ICP, not "empresas"), the problem in the customer's words, the
differentiator, the measurable outcome, the proof.

**A.3 Awareness mismatch check.** Common ones: unaware audience with
product-first copy; most-aware audience buried in education; solution-aware
audience with a generic value proposition that does not differentiate. Also
flag copy that reads AI-generated (see Step 2).

**A.4 Before/after rewrites.** Every significant issue gets a concrete
rewrite, never an abstract recommendation:

```
ANTES:   "Ayudamos a las empresas a crecer con tecnología inteligente."
DESPUÉS: "Equipos de operaciones de e-commerce de 10 a 50 personas usan
          [producto] para ahorrar 6 horas semanales de reportes manuales."
POR QUÉ: Nombra el ICP, cuantifica el resultado y usa las palabras del
          cliente. Encaja con la etapa "consciente de la solución".
```

Minimum rewrites: headline, subheadline, primary CTA, one body paragraph (or
their equivalents for a post or ad). Add more for any dimension below 6.

For a social post saved in the planner, `validate_social_post` runs the
platform's own check against brand guidelines, tone and strategy. It spends
AI credits and needs approval: offer it when the user wants a recorded score.

When the copy comes from the client's data, compare it with what performed:
if `get_social_post_performance` shows a different hook or format winning,
say so with the numbers.

---

## MODE B — GENERATE

**B.1 Confirm scope:** a full page (home, landing, pricing, about, product),
a single element (headline, CTA, subject line, ad, bio, meta description,
post caption) or a sequence (email series, ad variations, post series).

- Full pages and emails: read `references/page-structures.md` for section
  templates.
- Social posts and ads: the same file has channel notes and length limits.
- Single elements: write inline with at least 3 strong alternatives.

**B.2 Principles.** Every piece must:
- open at the reader's awareness level;
- enter through the reader's real situation, friction or desired outcome,
  not a forced pain hook;
- use the customer's own words (from audiences, pain points, search terms);
- speak to the specific ICP and follow the brand profile's voice fields;
- answer at least one key objection before the CTA;
- end with a single, clear, low-friction action.

Headline frameworks are thinking tools, not visible templates.

**B.3 Headlines.** Write 5 options from different angles; do not label the
frameworks unless asked:
- **Problem → solution:** "[Lector] puede [resultado] sin [fricción]."
- **Before-after-bridge:** "[Situación actual]. [Producto] te lleva a [mejor estado]."
- **Specific outcome:** "[Número] [rol] usan [producto] para [resultado] en [plazo]."
- **Fear reversal:** "[Producto] te ayuda a evitar [riesgo] antes de que se convierta en [consecuencia]."
- **Identity:** "[Producto] para [ICP orgulloso del resultado]."

Rank them by fit for the awareness stage and explain the top pick in one line.

**B.4 CTAs.** Three alternatives per placement. First person ("Quiero mi
prueba gratis" over "Empezá tu prueba"), explicit value ("Recibir mi
informe", not "Enviar"), lower perceived risk ("Probalo 14 días gratis"),
specific ("Descargar la guía de precios 2026"). Urgency only when it is real
and specific. Never invent offers, prices, discounts or deadlines the client
has not confirmed.

---

## Step 3: Output

Match length to scope: one headline gets a tight inline answer; a landing
page gets a structured report.

**VALIDATE:**
```
VALIDACIÓN DE COPY
Supuestos: [what was inferred, not read or provided]
Etapa de conciencia: [stage]
Puntaje: X/60 (X/100) — Claridad X · Persuasión X · Especificidad X ·
  Emoción X · Acción X · Alineación X
Principales problemas + reescrituras:
  1. [problema] → [reescritura]
  2. …
[Detalle antes/después]
```

**GENERATE:**
```
COPY
Alcance: [what was produced] · Supuestos: [...] · Etapa: [...]
[Copy by section or element]
Titulares: [5 options] · Recomendado: [pick + one-line reason]
```

Translate the labels to the user's language.

## Saving

The copy is a draft in the chat. To store it, offer the write tool that
fits, if it is in your tool list. The user approves each call.

- A rewrite of a social post that exists: `apply_social_post_changes` with
  only the fields that change (title, copy, cta, hashtags, hook, script).
- A new social post: `create_social_post_draft`. A new article:
  `create_website_article_draft`. Both are saved as ideas, never published.
- A rewrite of a website page that exists: `apply_website_seo_changes`
  (title tag, meta description, body, excerpt).
- A plan for a piece not written yet: `create_content_brief`.
- Emails and ads have no copy write tool: give the copy ready to paste.

Never say the copy was saved, scheduled or published unless the tool call
succeeded.

## Related Skills

- `marketing-brand-voice` — when the brand profile's voice is missing or thin, or the
  user asks whether copy "suena a la marca".
- `marketing-competitors-analysis` — when the differentiator is unclear or
  the angle may be overused in the market.
