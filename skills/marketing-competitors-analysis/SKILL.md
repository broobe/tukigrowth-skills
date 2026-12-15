---
name: marketing-competitors-analysis
version: 2.0.0
description: >-
  Compare competitors, pricing, messaging and market gaps from registered evidence, and define the client's positioning: value proposition, category and reasons to believe.
category: strategy
tags:
  - competitors
  - competitive-analysis
  - positioning
  - value-proposition
  - differentiation
  - swot
  - market-insights
  - pricing
  - benchmarking
eligibility:
  modules:
    - market_insights
    - business_context
loading:
  mode: on_demand
---

# marketing-competitors-analysis

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

Record observation date and source per fact when known. Mark undated prices
or stale claims as needing verification before using them in a decision.
When sources conflict, preserve both dates and scopes. Avoid inferring that
a missing feature in a listing is absent from the product.


Competitive intelligence at three depths, same strategic foundation.

- **QUICK** — up to 3 direct competitors: positioning map and top 3 opportunities.
- **STANDARD** — 5–7 competitors across tiers: messaging, pricing, features,
  content and social gaps, steal-worthy tactics, monitoring plan.
- **DEEP** — STANDARD plus review mining, switching narratives and
  "[client] vs [competitor]" page briefs.

Pick the depth from context: a casual question → QUICK; an explicit report →
STANDARD; a launch, repositioning or investor decision → DEEP. If unclear,
ask: "¿Querés un panorama rápido, un informe completo o un análisis profundo
con reseñas y narrativas de cambio?" (in the user's language).

Answer in the user's language (Spanish, English or Portuguese).

## Evidence Rule (Read First)

You cannot browse the web, search engines, review sites, ad libraries or
social profiles. Every fact about a competitor (headline, price, feature,
rating, posting frequency) must come from:

1. **TukiGrowth data:** `list_competitors`, `list_market_signals`,
   `list_benchmark_groups`, `list_benchmark_metrics`.
2. **Text the user pastes or states** in the chat (their homepage copy,
   pricing page, ads, reviews, notes from calls).

Tag each competitor fact with its source: `[TukiGrowth]`, `[usuario]`, or
`[sin dato]`. Never fill a cell from memory or plausibility; write
`[sin dato]` and list it as a gap the user can fill. Inferences (your
reading of positioning, opportunities) are fine, but label them as analysis
and say which facts they rest on.

---

## Step 0: Context From TukiGrowth

Read before asking:

- `list_competitors` — the competitors the agency registered. Summary rows
  hold description, category, niche, target market, service overlap,
  channels where they compete, strengths, weaknesses and notes. Call it with
  mode="detail" for value proposition, pricing and social profiles.
- `list_market_signals` — observed moves, typed as launch, content change,
  pricing change, channel move, hiring or partnership, with a severity of
  info, warning, opportunity or threat. Filter by `signalType` or `severity`.
- `list_benchmark_groups` and `list_benchmark_metrics` — the sets of
  competitors compared together and the measurements recorded for them. Use
  these numbers before asking the user for any.
- `get_brand_profile`, `get_strategy` — the client's positioning,
  differentiator and objectives.
- `list_audiences`, `list_pain_points` — the ICP and the problem solved.

For QUICK with existing records, assume a general overview unless specified. Otherwise ask only what affects the decision, chiefly: **what decision is this
analysis informing?** (launch, repositioning, pricing, content/SEO, investor
deck, general understanding). The same landscape reads differently for each.

If the user skips questions, proceed and list the assumptions.

---

## Phase 1: Competitor Set

### 1.1 Tiers

| Tier | Definition | Count |
|------|------------|-------|
| **Direct** | Same product, same audience, same market | 3–5 |
| **Indirect** | Different product, same problem | 2–3 |
| **Aspirational** | Leaders the brand wants to become | 1–2 |

QUICK: direct only (3 max). STANDARD / DEEP: all tiers.

### 1.2 Building the Shortlist

1. Start from `list_competitors`; classify each into a tier.
2. Look for names the data already implies: competitor brands in
   `list_search_terms` or `list_keywords` (people searching for them),
   brands mentioned in `list_market_signals`.
3. For STANDARD or DEEP, if fewer than needed, ask the user who they lose deals to, who clients
   compare them with, and who they admire. You may suggest well-known
   players in the category as **candidates to confirm**, clearly marked as
   unverified, without attributing any facts to them.

For QUICK, proceed directly with up to three registered or user-specified
direct competitors, even with partial evidence. Report gaps in the result.
If none are known, ask for names. For STANDARD confirm ambiguous shortlists.
For DEEP confirm new candidates and scope. Skip already answered questions.
When confirmation is needed, use this format:

```
COMPETIDORES — confirmá antes del análisis:
Directos: A [TukiGrowth], B [TukiGrowth], C [candidato, sin verificar]
Indirectos: D, E · Aspiracional: F
¿Agregás, sacás o cambiás alguno?
```

### 1.3 Filling the Gaps

For STANDARD or DEEP, for the confirmed set, list which facts are missing per level and ask the
user for them in one message: e.g. "Pegá el titular y la propuesta de valor
de la home de B, y su página de precios si la tenés." For ads, suggest they
copy creatives from the Meta Ad Library or Google Ads Transparency Center and
paste them. For DEEP, ask for 10–20 reviews per direct competitor
(Google Maps, Mercado Libre, G2, Capterra, Trustpilot, Reddit or app stores,
whichever fits the category).

If the user cannot provide them, continue with `[sin dato]` and say how that
limits the conclusions.

For the client's own side, read its data instead of asking:
`list_website_content`, `list_social_posts`, `get_social_analytics_summary`,
`list_ads`, `list_keywords`, `get_analytics_summary`.

---

## Phase 2: Analysis

Table templates for every block below are in
`references/analysis-templates.md` (read it with `read_skill_file`).

**2.1 Messaging and positioning [ALL]** — per competitor: headline,
subheadline, value proposition, target audience, differentiator, tone,
social proof type, primary CTA.

**2.2 Positioning map [ALL]** — two axes relevant to this market (default:
simple ↔ powerful, budget ↔ premium; adjust to the category, e.g. local ↔
national, artisanal ↔ industrial). Interpret it in one paragraph: crowded
territory, empty territory, where the client sits and whether that is
intentional. Only plot competitors with enough evidence; list the rest apart.

**2.3 Pricing [STANDARD / DEEP]** — plans, entry price, model, visibility,
trials and discounts. Read: above, at or below market; transparent or
gated; anchoring tactics; value before numbers.

**2.4 Features or offer [STANDARD / DEEP]** — Full / Partial / No / Beta.
Flag the client's moats, its gaps, and features unique to one competitor.

**2.5 Content and SEO [STANDARD / DEEP]** — topics, formats, depth,
comparison pages. Content gaps: covered by all competitors (critical), by
2+ (high), by 1 (opportunity). Compare with the client's
`list_website_content` and `list_keywords`.

**2.6 Social [STANDARD / DEEP]** — primary vs. neglected platforms, cadence,
top formats. Neglected platforms are opportunities. Compare with the
client's `get_social_analytics_summary`.

**2.7 Review mining [DEEP]** — only from reviews the user pasted: top
praise, top complaints, switching reasons, use cases. Complaints about
competitors are direct product and messaging opportunities.

---

## Phase 3: Strategy

**3.1 SWOT for the client [ALL]** — strengths, weaknesses, opportunities,
threats, each with the evidence it rests on.

**3.2 Steal-worthy tactics [STANDARD / DEEP]** — 5–8 proven tactics
competitors use and the client does not, adapted (not copied) to the
client's voice: source, what they do, why it works, how to adapt, effort,
impact.

**3.3 Differentiation [ALL]** — evaluate the angles: category (own a
sub-category), audience (a segment others ignore), feature, philosophy or
method, experience (support, community, UX). For the top 1–2: positioning
statement, sample headline, proof points, and how it shows on the website,
social and CTAs.

**Positioning statement.** When the request is the client's own positioning
or value proposition, this is the deliverable and the phases above are only
as deep as it needs.

Start from what the client already states: `valueProposition`,
`differentiators`, `competitiveAdvantages` and `keyMessages` in
`get_brand_profile`, and `positioning` in `get_strategy_full`. The real
alternative is often not a competitor: include doing nothing, a spreadsheet
or doing it in-house.

Map capability → customer outcome → proof that can be checked. Compare two
candidate positions on relevance to the buying trigger, distinctiveness,
credibility and the client's ability to deliver. Missing competitor data
does not prove exclusivity: reject "the only", "the fastest" and guaranteed
results without evidence, and offer a benefit that can be shown instead.
Say who is a poor fit.

Return one recommended statement covering segment, situation, category,
alternative, benefit and proof; the rejected alternative and the tradeoff;
one proof gap; and one question to validate it with a customer. Give it in
the fields where it is stored: value proposition and differentiators
(Business context) and positioning (Strategy). With no proof yet, give a
provisional promise and the plan to earn the proof.

**3.4 "[Client] vs [Competitor]" pages [DEEP]** and **3.5 Switching
narratives [DEEP]** — templates in `references/analysis-templates.md`. Base
switching reasons on mined reviews, not assumptions.

**3.6 Monitoring plan [STANDARD / DEEP]** — checklist and competitive
response playbook in `references/report-and-monitoring.md`. Recommend
recording each observed move as a market signal so the next analysis starts
from data.

---

## Output

**QUICK** — in the chat:

```
PANORAMA COMPETITIVO: [Cliente]
Competidores: A, B, C · Posición: [one sentence]
Mapa: [text map]
Mayor ventaja: … · Mayor brecha: … · Territorio libre: …
3 oportunidades: 1. … 2. … 3. …
Datos faltantes: [list of [sin dato] that matter most]
```

**STANDARD / DEEP** — a structured report in the chat, following the outline
in `references/report-and-monitoring.md`. Always close with the evidence
gaps and the top 3 next actions.

Translate the labels to the user's language.

## Saving

The analysis is a draft in the chat. There is no write tool for competitors
or market signals today: give the entries ready to add in Market Insights,
using the fields above (a competitor's strengths, weaknesses, pricing and
value proposition; a signal's type and severity), or offer `create_task` so
the team records them.
Never say anything was saved unless the tool call succeeded.

## Related Skills

- `marketing-copywriting` — turn the differentiation angle into copy.
- `marketing-brand-voice` — position the voice in territory competitors
  do not occupy.
