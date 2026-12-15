---
name: marketing-performance-analysis
version: 1.1.0
description: >-
  Investigate why a metric changed across web, store, ads, search, social or email, and analyze repeat purchase, churn and renewals. Use metrics for definitions and paid-media for budget changes.
category: metrics
tags: [performance-analysis, diagnosis, retention, churn, metrics, marketing]
eligibility:
  modules: [analytics, ads, ecommerce, email, services]
loading:
  mode: on_demand
---

# Performance Analysis

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

## Start from the summary, then drill

Name the KPI, the period and the comparison before reading.
`get_analytics_summary` and `get_social_analytics_summary` return the
previous period of the same length and a `changes` field, and the ads
overview returns its change against the previous period: quote those. The
store and Search Console summaries return one period only: to compare, call
the tool again with the earlier dates of the same length and show both
readings side by side with their difference.

| Question is about | Summary | Where to drill |
|---|---|---|
| Sales, orders, ticket | `get_store_analytics_summary` | `topProducts`, `statusBreakdown`, refunds in the same result; `list_orders` to inspect single orders |
| Traffic, conversions | `get_analytics_summary` | its sources by source / medium |
| Organic search | `get_search_console_summary` | its top queries and pages |
| Ads | `get_ads_account_overview` | `list_ads_findings` (what the platform already detected, with evidence), `get_ads_pacing`, `list_live_campaign_breakdown` for one campaign, `get_live_campaign_serving` for lost impression share, `list_search_terms` |
| Social | `get_social_analytics_summary` | `get_social_post_performance` |
| Email | `list_email_reports` | per-send rows |
| Leads | `list_leads` | `list_lead_sources` |

Check `list_ads_findings` before building your own ad diagnosis: the
platform may already have named the problem.

## Rule out measurement first

Before explaining a change by customer behavior, check: an incomplete
period (the last 2 to 3 days undercount conversions), a source that returns
`unavailable` or `truncated`, a tracking or conversion setup change, mixed
currencies, and seasonality against the same period last year when the
user has it. When web analytics drops but store orders hold, suspect the
tag, not demand. If tracking broke, say which window is reliable and stop
the diagnosis there.

## Decompose

Split the change into volume, rate and value, using only figures the tools
returned. For revenue = orders × average order value: volume effect =
(orders₁ − orders₀) × AOV₀, value effect = orders₁ × (AOV₁ − AOV₀). The two
add up to the change. Say these are your calculations.

Then check mix. A total rate can fall while every channel improves, because
traffic moved toward the channel with the lower rate. Compare within
segments (source, campaign, platform, product) before blaming the creative
or the page.

## Repeat purchase, churn and renewals

Be exact about what the data can answer.

- **Stores.** `get_store_analytics_summary` returns `newCustomers` and
  `returningCustomers` for the period: the share of returning buyers and
  its change is the retention signal TukiGrowth measures.
  `get_ecommerce_stats` gives all-time customers, buyers and average ticket.
  `list_customers` rows carry `ordersCount`, `totalSpent` and `lastOrderAt`,
  but it is paginated: a page describes those customers, not the base.
- **Cohorts.** No tool returns a cohort table. For a 90-day repeat rate the
  user must supply, or export, first-time buyers with a full 90 days
  observed and how many bought again. Exclude buyers who have not had the
  full window. Do not estimate a cohort rate from one page of orders.
- **Subscriptions and retainers.** `list_service_contracts` returns MRR,
  status and start, end and renewal dates. Customer churn for a period =
  contracts open at the start that ended in it ÷ contracts open at the
  start. Keep new contracts apart, and revenue churn apart from customer
  churn.
- **Lifetime value.** Report observed value over a stated horizon. Never
  project a lifetime from one month, and say when a figure is revenue and
  not margin.

## Answer

Lead with the change and its size. Quantify the main driver and keep it
apart from the cause, which is a hypothesis until a breakdown supports it.
Rank the explanations by evidence, name the one check that could disprove
the leading one, and close with one next step and who should take it. For a
budget change use marketing-paid-media.
