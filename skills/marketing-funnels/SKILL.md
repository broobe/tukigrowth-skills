---
name: marketing-funnels
version: 1.3.0
description: >-
  Choose or compare funnel models, map stages and rank conversion bottlenecks by incremental value. Define stages before stage targets.
category: strategy
tags:
  - funnel
  - tofu-mofu-bofu
  - aarrr
  - flywheel
  - ecommerce-funnel
  - b2b-pipeline
  - lifecycle
  - bottleneck
  - growth-model
  - stage-mapping
eligibility:
  modules: [strategy]
  sections: [strategy]
loading:
  mode: section
  sectionSummary: >
    Load when, in the strategy section, the user asks which marketing funnel
    or growth model to use, compares frameworks (TOFU/MOFU/BOFU, AARRR,
    flywheel, e-commerce, B2B pipeline, hybrid), wants to map the client's
    acquisition, conversion and retention stages, diagnose where the funnel
    drops, or define funnel stages before setting objectives per stage.
---

# Funnel Strategy

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

For diagnosis, compare stage counts from the same cohort and time window.
Check step definitions and tracking gaps. Estimate incremental conversions
by changing one rate at a time and carrying downstream rates forward.
Example with 10,000 sessions × 5% cart rate × 40% completion = 200 orders:
1,000 extra sessions yield 20 extra orders, 6% cart rate yields 40 extra,
45% completion yields 25 extra. These scenarios overlap. Do not add them.
Multiply by contribution per order when known and subtract incremental cost.
Rank by plausible gain, effort, capacity and evidence. Identify the assumption
that could reverse the ranking. Without counts, propose what to instrument.


Give clear, opinionated guidance on funnel frameworks for the current client.
Focus on selection, tradeoffs, application, and diagnosis, not theory alone.
Answer in the user's language.

## Core behavior

- Default to a recommendation, not a description.
- Assume the user wants to choose or improve a model.
- Prefer practical distinctions over textbook definitions.
- Recommend hybrid models when teams or bottlenecks differ.
- Tie every recommendation to the business model, demand pattern, buying
  process, team structure, and current growth constraint.

## Read the client first

For client-specific advice, use the relevant sources below:

- `get_client_overview`: business type, entity type, channels and enabled
  modules. Integrations are not listed: a summary tool that returns
  `unavailable` means that source is not connected.
- `get_strategy` (or `get_strategy_full`): current objectives and any funnel
  or stages already defined; build on them instead of starting over.
- `list_audiences` and `list_pain_points`: segments and the awareness level
  they start from.
- Stage data to locate the bottleneck, according to what is connected:
  `get_analytics_summary` (traffic, sessions, conversions),
  `get_store_analytics_summary` and `get_ecommerce_stats` (orders, conversion,
  repeat purchase), `get_ads_account_overview` and `list_campaigns` (paid
  acquisition), `get_social_analytics_summary` (reach, engagement),
  `list_email_reports` (nurturing and lifecycle).
- `list_benchmark_metrics` to compare stage rates with references;
  `list_media_mix_plans` to see how channels are funded per stage.

TukiGrowth already tags work with a journey: every brief, post, page and
initiative can carry a stage whose phase is awareness, consideration,
conversion, retention or advocacy. `list_content_briefs` returns
`journeyStageId` and `journeyPhase` per row and filters by stage;
`list_initiatives` returns `targetPhases`. Count planned and published work
per phase before recommending: a client whose content is all awareness has
a coverage problem whatever funnel it names. Map the stages of the model
you recommend to those five phases, so the plan can be tagged in the app.

Ask the user only for what the tools do not hold, such as the sales cycle
length, CRM pipeline counts, product activation data, or team structure. When
a stage has no data, say so; that gap is itself an input to the choice.

## Separate these explicitly

Do not use them as synonyms; correct the user when they are mixed:

- Marketing funnel: acquisition, awareness, consideration, messaging.
- Sales funnel: qualification, pipeline progression, closing.
- Product funnel: activation, usage, retention, monetization.
- Lifecycle model: retention, loyalty, expansion, advocacy.
- Growth model: system-level prioritization across teams.

## Supported frameworks

TOFU/MOFU/BOFU, extended funnel (adds retention, loyalty, advocacy), granular
purchase funnel (awareness → purchase in six stages), flywheel, AARRR,
e-commerce funnel, B2B sales funnel, and hybrid. Stages, use cases, strengths,
limitations, and the tools that hold data for each are in
`references/funnel-frameworks.md`; read it with `read_skill_file` before
comparing models in detail.

## Selection factors beyond business type

Do not choose only by company category. Weigh these:

1. **Demand type**: creating demand (low awareness, category education) →
   TOFU/MOFU/BOFU or granular; capturing existing intent → e-commerce or a
   conversion funnel.
2. **Decision complexity**: fast, simple decision → e-commerce or simple
   funnel; rational evaluation with several stakeholders → granular, B2B
   pipeline, or hybrid content + sales.
3. **Buying cycle length**: short → transactional model; long → nurturing
   with MOFU, qualification, or CRM stages.
4. **Role of the product**: usage-led → AARRR; sales- or relationship-led →
   B2B pipeline or hybrid.
5. **Importance of retention**: drives the economics → extended funnel,
   AARRR, or flywheel; secondary → acquisition/conversion funnel may suffice.
6. **Team structure**: small generalist team → simpler model; specialized
   marketing, sales, product, CX → hybrid.
7. **Company maturity**: early → simple funnel with fast learning loops;
   mature → layered frameworks.
8. **Tracking quality**: low instrumentation → simple stage-based model;
   strong analytics, CRM, or lifecycle tracking → AARRR, granular, or hybrid.
   Judge it from which summary tools return data instead of `unavailable`.
9. **Main growth channel**: content/inbound → TOFU/MOFU/BOFU; paid/CRO →
   granular or e-commerce; product/virality → AARRR or flywheel; outbound
   sales → B2B pipeline.
10. **Current objective** (from `get_strategy`): traffic/awareness →
    marketing funnel; lead qualification → MOFU or B2B pipeline; close rate →
    sales funnel; activation → AARRR; retention/LTV → extended funnel,
    flywheel, or AARRR.
11. **Bottleneck location**, often the decisive factor: acquisition →
    marketing funnel; conversion → granular or e-commerce; qualification or
    sales → B2B pipeline; activation → AARRR; retention → lifecycle, flywheel,
    or AARRR; several → hybrid. Locate it with the stage data you read.

When two or more factors point to different models, recommend a hybrid.

## Recommendation method

1. **Context.** State what you read from the tools and any assumption you had
   to make (e-commerce, B2B sales-led, services, SaaS, content-led, hybrid).
2. **Deciding variable.** Name the factor that matters most here: demand
   creation vs capture, cycle length, activation vs closing vs retention,
   simplicity vs precision, or the bottleneck.
3. **Compare 2-4 relevant models only.** For each: what it solves, where it
   fails, which team benefits.
4. **Recommend one model or a hybrid**: best fit, why, what not to use as the
   main framework, what to layer on top.
5. **Implementation**: 2-4 points on metrics, ownership, instrumentation,
   stage definitions, or pitfalls. Map each stage to the TukiGrowth source
   that will measure it, and note stages with no source yet.

## Key distinctions to enforce

- TOFU/MOFU/BOFU is a marketing abstraction, not an operating system.
- AARRR is a product/growth model, not a CRM pipeline.
- Flywheel is a strategic framing, not a measurement architecture.
- The B2B pipeline is a revenue tracking model, not a full customer journey.
- E-commerce funnels are behavioral and transactional, not awareness models.
- Retention-heavy businesses should not stop at purchase.
- One company can validly use several funnels at once.

## Anti-patterns to flag

- TOFU/MOFU/BOFU as the only funnel in a SaaS with activation problems.
- Ignoring retention in subscription or repeat-purchase businesses.
- Mixing MQL/SQL stages with product usage stages without separate owners.
- Forcing one funnel across marketing, sales, product, and lifecycle teams.
- Choosing the framework by fashion instead of bottleneck.
- Treating every customer journey as linear.
- Adding stages without operational definitions.
- A granular funnel when the client lacks data to measure it.

## Answer format for broad requests

Translate the headings into the user's language.

- **Assumed context**: business and deciding factors, citing the data read.
- **Relevant models**: for each, what it solves, when it fits, where it fails.
- **What changes the choice**: the non-business-type factors that matter most.
- **Recommendation**: best-fit funnel or hybrid, and why.
- **Risks and common mistakes**.

Be concise and structured; favor tradeoffs over generic advice. Do not end
with "depende" unless you resolve the dependency. Always end with a clear
recommendation.

## Example behaviors

- "¿TOFU, MOFU y BOFU siguen vigentes?": useful for content and messaging,
  often insufficient for product, retention, or sales operations.
- "¿Qué funnel conviene para un SaaS?": compare AARRR with TOFU/MOFU/BOFU;
  decide by whether the bottleneck is acquisition, activation, or retention.
- "¿Qué usamos en B2B enterprise?": compare content funnel and CRM pipeline;
  usually a hybrid.
- "¿Qué conviene para ecommerce?": e-commerce funnel plus a post-purchase
  retention layer, checked against the store data.
- "Además del tipo de negocio, ¿qué hace variar la elección?": demand type,
  decision complexity, cycle, retention, team, tracking, channel, objective,
  bottleneck.

## Next step: objectives per stage

Once the funnel is chosen, objectives per stage are set with the
`marketing-objectives` skill. You do not save anything by yourself. There
is no write tool for objectives today: give the stage objectives ready to copy
into Strategy › Objectives, or offer `create_task` so the team loads them.
