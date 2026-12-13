# Funnel frameworks: catalogue

For each framework: stages, when to use it, strengths, limitations, and the
TukiGrowth tools that hold data for its stages.

## TOFU / MOFU / BOFU
Stages: top (awareness), middle (consideration), bottom (decision).

Use for: content strategy, demand generation, messaging by awareness and
intent level, simple inbound planning.

Strengths: intuitive; useful for content mapping; easy for non-specialists.

Limitations: too abstract for detailed reporting; weak for product analysis;
weak for retention-heavy businesses.

Data: `get_analytics_summary`, `get_social_analytics_summary`,
`list_email_reports`.

## Extended funnel
Stages: TOFU, MOFU, BOFU, Retention, Loyalty, Advocacy.

Use for: lifecycle marketing, subscription and repeat-purchase businesses, CRM
and email automation strategy.

Strengths: includes post-purchase economics; better for LTV-oriented strategy.

Limitations: less precise than product or CRM models; vague if stages are not
operationalized.

Data: the TOFU/MOFU/BOFU sources plus `get_store_analytics_summary` and
`get_ecommerce_stats` (repeat purchase) and `list_email_reports` (lifecycle).

## Granular purchase funnel
Stages: Awareness, Interest, Consideration, Intent, Evaluation, Purchase.

Use for: diagnosing conversion drop-offs, precise stage-based messaging,
non-trivial purchase journeys.

Strengths: more precise than TOFU/MOFU/BOFU; useful for optimization and
analysis.

Limitations: overkill for small teams; still focused on acquisition to
purchase.

## Flywheel
Phases: Attract, Engage, Delight.

Use for: customer-led and referral-led growth, retention and
experience-driven businesses.

Strengths: reframes growth as compounding customer value; aligns marketing,
CX, and retention.

Limitations: not a KPI model by itself; too conceptual without operational
layers underneath.

## AARRR
Stages: Acquisition, Activation, Retention, Revenue, Referral.

Use for: SaaS, apps, product-led growth, startup growth systems.

Strengths: includes activation and retention explicitly; fits product and
growth teams.

Limitations: maps sales pipelines poorly; can miss stakeholder complexity in
enterprise sales. Activation and in-product usage are usually not in
TukiGrowth; ask the user for them.

## E-commerce funnel
Stages: Discovery, Product view, Add to cart, Checkout, Purchase, Repeat
purchase.

Use for: DTC, retail e-commerce, transactional conversion optimization.

Strengths: highly operational; behavior-based; clear conversion metrics.

Limitations: too narrow for consultative buying; weak as a content or
education model.

Data: `get_store_analytics_summary`, `get_ecommerce_stats`,
`get_analytics_summary`, `get_ads_account_overview`.

## B2B sales funnel
Stages: Lead, MQL, SQL, Opportunity, Closed won.

Use for: CRM pipeline management, sales-led go-to-market, long multi-
stakeholder deals, revenue operations.

Strengths: clear handoffs, pipeline visibility, forecasting, ownership across
marketing and sales.

Limitations: weak for product usage; weak for retention unless extended.
Pipeline stage counts may live in the client's CRM; ask the user when the
tools do not return them.

## Hybrid model
Combine models when different teams need different views:

- TOFU/MOFU/BOFU for content
- MQL/SQL/Opportunity for sales
- AARRR for product and growth
- Retention/advocacy for lifecycle

Default to hybrid when the organization has several teams, motions, or
bottlenecks. Give each layer an owner and keep stage definitions separate.
