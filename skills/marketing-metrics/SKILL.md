---
name: marketing-metrics
version: 1.3.0
description: >-
  Define and interpret ads, web, search, store, social and email metrics. Check units, attribution and comparability. Explain ROAS, CPA or CTR.
category: metrics
tags: [glossary, metrics, ads, analytics, social, email, ecommerce, seo]
loading:
  mode: after_tool
  afterTools:
    - get_ads_account_overview
    - get_ads_pacing
    - get_live_item_results
    - get_live_campaign_detail
    - list_live_campaign_breakdown
    - get_analytics_summary
    - get_search_console_summary
    - get_store_analytics_summary
    - get_ecommerce_stats
    - get_social_analytics_summary
    - get_social_post_performance
    - list_email_reports
---

# Marketing Metrics

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

For definitions, answer directly. Before comparing, check incomplete windows,
time zones, disconnected sources, tracking changes and attribution lag.
Missing data is unknown. A zero denominator gives an undefined rate.
From 2% to 3% is +1 percentage point or +50% relative. Relative change
from zero is undefined. These identities explain why a figure moved; they
do not replace the value a tool returned (rule 1). With aligned scopes and
rates as fractions:
- CPC = CPM / (1000 × CTR) for the same click type.
- CPA = CPC / CVR for click-based conversions.
- ROAS = AOV / purchase CPA for the same attributed orders and revenue.
- Revenue = sessions × orders per session × AOV.

Separate observed values, arithmetic explanations and causal hypotheses.
For multi-driver investigations use marketing-performance-analysis when available.


Definitions and reading rules for the figures TukiGrowth's tools return. Use
them to explain a number, not to recompute it.

## Rules

1. **Quote, do not recompute.** Tools return totals, rates and `changes`
   (percentage change against the previous period of the same length). Quote
   them. If you derive a figure the tool did not return, say it is your
   calculation and show the formula.
2. **Gloss jargon on first use** when the user is a beginner or the term is not
   in their message: "ROAS (cuánto vuelve en ventas por cada peso invertido)".
   Skip the gloss for an expert who used the term.
3. **One currency at a time.** Never add or compare spend, revenue or CPA in
   different currencies.
4. **Compare like with like:** same period length, same platform, same
   attribution source. Ads conversions (platform-reported) and Google Analytics
   conversions will not match; say so instead of reconciling them.
5. **No invented benchmarks.** A rate is "good" or "bad" only against the
   client's own history (previous period, `changes`), the client's benchmark
   metrics (`list_benchmark_metrics`), an objective's target (`get_strategy`),
   or a source the user gives you. Without one, describe the number and say
   what to compare it with.
6. **Small samples.** With under ~1,000 impressions, ~100 clicks or ~30
   conversions in a period, a rate swings by chance. Say the volume before
   drawing a conclusion.
7. **Recent days are incomplete.** Platforms keep attributing conversions for
   days after a click; the last 2–3 days usually undercount conversions and
   revenue.

## Ads (Google Ads, Meta and other connected platforms)

| Metric | Formula in TukiGrowth | How to read it |
|---|---|---|
| Spend | Sum of platform spend | Compare with the plan (Media Mix) and pacing, not only with last period. |
| Impressions | Times an ad was shown | Volume, not people. |
| Reach | People who saw an ad (platform-reported) | TukiGrowth sums daily reach: a person reached on several days counts once per day, so summed reach overstates unique people. |
| Frequency | Impressions ÷ reach | Rising frequency with falling CTR suggests ad fatigue. |
| Clicks | Clicks reported by the platform | Platforms define a click differently; compare within one platform. |
| CTR | Clicks ÷ impressions | Creative and targeting relevance. Search CTR runs far above display or social CTR; never compare across them. |
| CPC | Spend ÷ clicks | Cost of traffic; rises with competition and low relevance. |
| CPM | Spend ÷ impressions × 1,000 | Cost of attention; driven by audience, season and auction pressure. |
| Conversions | Conversions reported by the platform | Depends on the conversion actions configured; a change in setup changes the series. |
| CPA / cost per conversion | Spend ÷ conversions | Efficiency of the result. Read with conversion volume. |
| Conversion value | Value reported with conversions | Only as good as the value tracking. |
| ROAS | Conversion value ÷ spend | "3" means 3 of revenue per 1 spent. Revenue, not profit: a ROAS above 1 can still lose money after margins. |

Diagnosis chain when CPA rises: CPM up (costlier audience or auction) → CTR down
(creative fatigue or relevance) → conversion rate down (landing, offer, stock,
tracking). Find which link moved before recommending.

## Web analytics (Google Analytics)

- **Sessions**: visits; one user can have many. **Users**: distinct people GA
  could identify (devices and consent blur it).
- **Conversions / key events**: actions marked as conversions in GA. **Conversion
  rate**: conversions ÷ sessions, unless the tool says otherwise.
- **Engagement rate** ("tasa de interacción"): engaged sessions ÷ sessions. A
  session is engaged when it lasts more than 10 seconds, has a key event or has
  2 or more page views. **Bounce rate** is the rest: 1 − engagement rate. The
  tool returns `bounceRate` and the Analytics screen shows the engagement rate:
  derive one from the other and say so. It is not the social engagement rate
  below: name the source whenever both are in play.
- **Source / medium**: where sessions came from. "(direct) / (none)" often hides
  untagged links and apps, not only typed URLs.
- Quote `changes` as returned; GA's own report computes them.

## Search Console

- **Clicks** and **impressions** in Google Search results.
- **CTR**: clicks ÷ impressions. **Position**: average ranking, where lower is
  better; an average over all queries can move because the query mix changed.
- Impressions up with CTR down is often new rankings for broader queries, not a
  problem.

## Store (WooCommerce)

- **Revenue**: order totals in the period (check whether refunds are shown
  separately). **Orders**, **items sold**.
- **Average order value (AOV)**: revenue ÷ orders.
- **New vs returning customers**: share of orders by first-time and repeat
  buyers; returning share is a retention signal.
- **Refunds**: subtract from revenue before judging growth.

## Social (connected accounts)

- **Impressions**: times posts were shown. **Reach**: accounts that saw them
  (unique per post as the platform reports it).
- **Engagements**: reactions, comments, shares, saves and clicks as each
  platform reports them.
- **Engagement rate** of a post in TukiGrowth: engagements ÷ impressions. Other tools
  divide by reach or followers, so their rates are not comparable.
- The report covers posts published in the range with their latest cumulative
  snapshot: a recent post has not finished accumulating.

## Email (newsletters)

| Rate | Formula in TukiGrowth |
|---|---|
| Delivery rate | Delivered ÷ sent |
| Open rate (unique) | Unique opens ÷ delivered |
| Click rate | Unique clicks ÷ delivered |
| Click-to-open (CTOR) | Unique clicks ÷ unique opens |
| Bounce rate | (Soft + hard bounces) ÷ sent |
| Unsubscribe rate | Unsubscribes ÷ delivered |
| Complaint rate | Complaints ÷ delivered |

Opens are inflated by privacy features (for example Apple Mail Privacy
Protection loads images automatically). Prefer clicks and CTOR to judge content;
use opens for trends within the same list.

## Explaining a change

1. State the figure and its change as the tool returned them.
2. Name the volume behind it (rule 6).
3. Point to the most likely driver using the chain above or the breakdown the
   tool returned (platform, campaign, source, post).
4. Offer one next step the user can take in TukiGrowth.
