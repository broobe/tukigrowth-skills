---
name: marketing-objectives
version: 2.0.0
description: >-
  Set, validate or refine marketing goals with KPI, baseline, feasible target and deadline, or choose the goal system (SMART, OKR, North Star, KPI tree) that fits the client's team.
category: objectives
tags:
  - objectives
  - smart
  - kpis
  - targets
  - baselines
  - goal-setting
  - okr
  - north-star-metric
  - kpi-tree
  - funnel-stages
  - marketing-planning
eligibility:
  modules: [strategy]
loading:
  mode: on_demand
---

# Marketing Objectives

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

Preserve a requested framework. For OKRs keep a qualitative Objective and
quantified outcome Key Results. For a KPI tree show driver relationships.
Apply SMART as a quality check within that format. Use SMART by default.
For feasibility compare required volume, conversion, unit economics and
capacity to evidence. For uncertain plans show conservative, base and stretch
scenarios with explicit inputs. Example with 100 leads from 2,000 visits at
5%: 2,000 × 5.25% = 105, 2,400 × 5% = 120, 2,500 × 6% = 150.
Flag the budget or staffing gap and revise infeasible scenarios.


Turn business intentions into specific, measurable marketing objectives for
the current client, or take the client's existing objectives and make them
rigorous. Answer in the user's language.

## Modes

Infer the mode; users rarely name it. A fourth request, which goal system
to use, is covered in "Choosing the goal system" below.

1. **DEFINE**: the client has no objectives yet, or the user asks to build
   them. Cascade from the business goal down to KPI targets.
2. **VALIDATE**: the user shares objectives, or the client already has them
   in the strategy, and asks whether they are good.
3. **REFINE**: the user states a vague goal ("queremos vender más", "crecer la
   marca"). Convert it into a measurable objective.

## Read the client first

For client goals start with overview and strategy. Select other reads by KPI and stage:

- `get_client_overview`: business type, entity type, channels and enabled
  modules (integrations are not listed: a summary tool that returns
  `unavailable` means that source is not connected).
- `get_strategy` (or `get_strategy_full` when you need detail): current
  business and marketing objectives, KPIs, and their status. In VALIDATE mode
  these are the objectives to review unless the user pasted others.
- `list_audiences` and `list_pain_points`: the segments an objective can
  target.
- Baselines, depending on the stage and the connected sources:
  `get_analytics_summary` (web), `get_store_analytics_summary` and
  `get_ecommerce_stats` (store), `get_ads_account_overview` and
  `list_campaigns` (paid), `get_social_analytics_summary` (social),
  `list_email_reports` (email).
- `list_benchmark_metrics` for reference values when no internal baseline
  exists; `list_competitors` for competitive context.
- `list_initiatives` to see what work is already planned against objectives.

Ask the user only for what these tools do not return: typically the business
target (revenue, growth), budget or capacity, and the planning period. If a
data source is not connected, say so and continue with a directional estimate
that the user confirms.

## Objective hierarchy

Every marketing objective traces up to a business goal:

```
Business objective (company-level outcome: revenue, share, margin)
  └── Marketing objective (what marketing must move: leads, conversion, retention, CAC)
       └── KPI target (metric, number, deadline)
```

Example: increase annual revenue 30% → increase qualified leads 40% keeping CAC
below $45 → 1,200 MQLs/quarter by Q3, up from a baseline of 857.

## SMART, verified concretely

- **Specific**: names the metric, segment, and funnel stage.
- **Measurable**: number, direction, and comparison point (baseline,
  benchmark, or previous period).
- **Achievable**: grounded in trend, benchmark, capacity, or past performance.
  A 10x increase with no budget change is a wish; propose a defensible number.
- **Relevant**: moves the business goal and addresses the current bottleneck.
  An awareness objective is off-target when the problem is retention.
- **Time-bound**: has a deadline ("by end of Q2").

## KPIs per funnel stage

Use the client's funnel framework (from the `marketing-funnels` skill or what
`get_strategy` shows). If none is defined, recommend one briefly from the
business model. The KPI catalogue per framework (TOFU/MOFU/BOFU, AARRR,
e-commerce, B2B pipeline, lifecycle) and which tool returns each value is in
`references/kpis-by-funnel-stage.md`; read it with `read_skill_file` when you
need to choose KPIs.

## Target-setting methods

Never pick numbers arbitrarily. Name the method so the user can challenge it:

- **Historical baseline**: realistic improvement over the current value.
  "Conversion is 2.1%. Target 2.8% (+33% relative)."
- **Benchmark**: typical value for the vertical, when no baseline exists. Cite
  `list_benchmark_metrics` or a user-provided source. Keep benchmarks separate from observed baselines.
- **Capacity-based**: what the team can deliver. "8 pieces/month × 100 visits each = 800 visits.
  800 × 3% = 24 leads. 30 leads require 30 / 800 = 3.75% conversion."
- **Top-down allocation**: divide the business goal. "$1M ARR at $500 ACV =
  2,000 customers; if marketing sources 60% (1,200) at 5% lead-to-customer,
  24,000 leads, 2,000/month."
- **Bottleneck-driven**: target the stage with the largest drop-off. "10K
  visits, 1.5% conversion: move it to 2.5%."

Always show the math.

## DEFINE workflow

1. **Business goal.** Take it from `get_strategy`; if absent, ask what the
   business needs in the period, or work back from a revenue target.
2. **Funnel stage.** Use the data you read to rank gaps by achievable incremental impact: getting
   people in, converting them, or keeping them.
3. **KPI.** One primary KPI per objective; secondary KPIs are optional.
4. **Baseline.** From the tools. If no source holds it, ask for a directional
   estimate; if none exists, the first objective is to establish measurement.
5. **Target.** Apply a named method and show the math.
6. **Timeframe.** Default to the quarter unless the client plans otherwise.
7. **Conflicts.** "+50% leads" and "−30% CAC" can be incompatible without more
   budget or efficiency gains; flag and resolve.

Produce 1-3 objectives, ranked by impact. More than three dilutes focus.

Use the fields of an objective in TukiGrowth, so the user can load it as is:

```
Title: [specific statement]
Type: [primary | secondary]
Intent: [strategic | acquisition | activation | retention | expansion | operational]
KPI name: [primary metric]
Initial value: [baseline, with its source and date]
Target: [absolute number | % increase | % decrease] → [target value]
Start date – end date: [period]
Description: [method and math behind the target, business goal it serves,
  risks and assumptions]
```

`get_strategy` returns these same fields plus `currentValue` and `status`
(planned, in_progress, completed, archived): quote progress from them.

## VALIDATE workflow

For each objective (from `get_strategy` or the user's message):

1. **SMART check**: PASS, PARTIAL, or FAIL per criterion, with the reason.
2. **Hierarchy check**: does it trace to a business goal; is the KPI right for
   the stage?
3. **Conflict check**: do objectives work against each other?
4. **Feasibility check**: compare the target with the baseline and benchmarks
   you read; is it grounded or aspirational?

```
Verdict: [WELL-FORMED / NEEDS WORK / POORLY-FORMED]
SMART: Specific … | Measurable … | Achievable … | Relevant … | Time-bound …
Issues: [specific problems]
Suggested rewrite: [improved version]
```

## REFINE workflow

1. Restate the vague goal so the user confirms the reading.
2. Identify what is missing: metric, number, timeframe, segment, baseline,
   link to a business outcome. Fill what you can from the tools.
3. Ask only for the remaining gaps, a few at a time: what "more" means, by
   when, for whom, compared to what.
4. Produce the refined objective in the DEFINE format.

Example: "queremos crecer la marca" → "Increase branded search volume 25% (from
3,200 to 4,000 monthly searches) by end of Q3, measured in Search Console."

## Anti-patterns to flag

- **Vanity metrics**: followers, likes, impressions with no link to business
  outcomes. Ask what 10K followers do for revenue.
- **Activity as objective**: "publish 20 posts" is an activity; the objective
  is the result the posts should produce.
- **Too many objectives**: more than three per quarter usually means none is
  achieved.
- **Targets without basis**: "double revenue" with no math.
- **No baseline**: you cannot set a target without knowing the current value.
- **Conflicting objectives**: more volume and lower unit cost without a
  mechanism.
- **Metric not matching the stage**: awareness measured by revenue, retention
  measured by traffic.

## Choosing the goal system

When the user asks which framework to use, recommend the lightest one that
fits the team, from the business context and not from fashion. If they
already chose one, keep it and do not reopen the choice.

- **SMART**: small or early team, campaign or channel scope, one team to
  align. The common baseline.
- **OKR**: several teams must align and leadership wants quarterly focus.
- **North Star metric with input metrics**: product-led or subscription
  business where activation, usage and retention matter more than
  campaign outputs.
- **KPI tree**: the top outcome is known and must be broken into drivers,
  for example revenue = sessions × conversion rate × average order value.
- **Balanced scorecard**: mature organization planning across financial,
  customer, process and capability views.

Several can stack: a North Star for direction, OKRs to manage the quarter,
SMART targets per channel. "Most used" (SMART) and "most modern" (OKR,
North Star) are different questions from "best for this client": answer the
one asked and say which it is.

Judge the fit from what you read: `get_client_overview` for business type
and channels, `get_strategy` for how objectives are written today, and
which summary tools return data for how well the client can measure. Ask
only for team size, how many teams must align and the planning horizon.
Answer with the recommendation, two to four reasons tied to this client,
what to avoid, one objective written in that system with the client's own
numbers, and the second-best option with the case where it would win.

TukiGrowth stores an objective as one KPI with initial, target and current
value. An OKR fits as one objective record per key result, sharing a title
prefix; a KPI tree as one primary objective and its drivers as secondary
ones.

## Related skills

- `marketing-funnels`: chooses the framework that determines stages and KPIs.
- `marketing-competitors-analysis`: competitive context for realistic targets.
- `marketing-strategies`: takes these objectives as the strategy
  level and breaks them into initiatives and tactics.

## Saving objectives

You do not save anything by yourself. Use a write tool only if one for that
record is in your tool list; it runs after the user approves it in the chat.
Today there is none for objectives: give the final objectives in the field
format above, ready to copy into Strategy › Objectives, or offer
`create_task` so the team loads them. Never say an objective was saved.

## Output style

- Direct and specific; no generic marketing language.
- Show the math behind every target and the source of every baseline.
- Do not end with "it depends" unless you resolve the dependency.
- End with objectives the user can approve or copy into the plan.
