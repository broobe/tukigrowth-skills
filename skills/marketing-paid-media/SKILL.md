---
name: marketing-paid-media
version: 1.1.0
description: >-
  Audit ad campaigns, pacing, search terms and budget allocation. Diagnose spend efficiency and propose bounded changes with guardrails.
category: paid_media
tags: [paid-media, paid_media, marketing]
eligibility:
  modules: [ads]
loading:
  mode: on_demand
---

# Paid Media

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

## Review delivery before optimizing

Start with `get_ads_account_overview`. Read `get_ads_pacing` for missing
budget detail and `list_media_mix_plans` for the plan the spend is measured
against (budget by channel and period). `list_live_ad_items` lists what is
on the platforms, with the live IDs the result tools need; `list_campaigns`
and `list_ads` are the ones authored in TukiGrowth. For a single item use `get_live_item_results` with aligned
dates and its live ID. Treat hasData=false as unknown. Inspect the
affected campaign with `get_live_campaign_detail`,
`get_live_campaign_serving` or `list_live_campaign_breakdown`.
Use `list_search_terms` for query intent and `list_ads_findings` for
leads to verify. Distinguish delivery restrictions from low demand.

Compare spend to the planned curve and mature conversions to target.
Use marketing-metrics for attribution and denominators. Inspect CPM, CTR,
CPC, CVR and value per order before locating a constraint. Segment by
objective, platform and currency. Protect branded demand and learning
periods from conclusions based only on blended ROAS.

For a reallocation show current and proposed budgets, deltas that reconcile
within each currency, constraints, expected marginal return assumptions,
rollback threshold and review window. Avoid extrapolating average ROAS
to incremental spend. If evidence is weak propose a bounded experiment.
Use `propose_ads_change` only for supported changes the user explicitly
asked for. After the user approves it in the chat, the proposal still waits
for an organization admin in Publicidad › Propuestas: nothing changed on
the platform yet. Check `list_ads_changes` for its status before saying a
change is live, and withdraw one with `cancel_ads_proposal`.
