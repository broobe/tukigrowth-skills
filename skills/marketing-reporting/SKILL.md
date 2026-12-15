---
name: marketing-reporting
version: 1.1.0
description: >-
  Prepare executive summaries, client updates or recurring performance reports from the figures TukiGrowth returns, with targets, decisions and follow-up actions.
category: metrics
tags: [reporting, executive-summary, client-update, metrics, marketing]
eligibility:
  modules: [analytics, ads, ecommerce, email]
loading:
  mode: on_demand
---

# Reporting

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

A report here is a document for someone who was not in the conversation:
the client, the account lead, the agency owner. It overrides the usual
three-part answer shape: write it in the structure below.

## Gather

Ask for reader, period and channels only if the request leaves them open.
Default to the last full calendar month against the month before.

| Part of the report | Tool |
|---|---|
| Objectives and progress | `get_strategy` (`kpiName`, `initialValue`, `targetValue`, `currentValue`) |
| Web | `get_analytics_summary` |
| Organic search | `get_search_console_summary` |
| Store | `get_store_analytics_summary` |
| Ads | `get_ads_account_overview`, then `get_ads_pacing` for budget detail |
| Social | `get_social_analytics_summary`, `get_social_post_performance` for the top posts |
| Email | `list_email_reports` |
| Work delivered | `list_tasks`, `list_social_posts`, `list_website_content` filtered by the period |

Pass the same date range to every tool. The web and social summaries
return the previous period and a `changes` field: quote those changes, do
not compute your own. The store and Search Console summaries return one
period: read the previous one with a second call and show both values. A tool that returns `unavailable` is a source not connected:
list it under "Not measured", never as zero. Reuse results already in the
conversation for the same period.

## Write

1. **Headline**: the business outcome of the period in one or two
   sentences, and the decision the reader has to take, if any.
2. **Objectives**: one row per objective with KPI, initial value, target,
   current value and whether it is on track for its end date.
3. **Results by channel**: a compact table with metric, value, previous
   value, change where the tool returned it, and source. One currency per table.
4. **What we did**: the work delivered, in counts and two or three named
   pieces, not a task log.
5. **What it means**: wins and risks, each tied to a figure above.
6. **Next period**: actions with owner role and date.

Keep revenue reported by ad platforms apart from store revenue: they
overlap and must not be added. Label a partial period as partial and
compare it with the same number of days. Say cause only when a breakdown
supports it; otherwise say the two things moved together. For a recurring
report keep the same metrics, order and windows as the previous one, and
flag any figure that was restated.

Match the reader: for the client, plain words and outcomes; for the team,
the diagnostic detail. Respect a requested length even if sections drop.

## Delivering

The report is text in the chat, ready to copy. The assistant cannot send
email or export a file. When the user wants a recurring digest instead of
a one-off report, offer `delegate_research_digest`: a background analysis
of the last 1 to 90 days, optionally repeated weekly, that spends credits,
needs approval and appears in the tasks section when it finishes. For a
change that needs investigating before it can be reported, use
marketing-performance-analysis.
