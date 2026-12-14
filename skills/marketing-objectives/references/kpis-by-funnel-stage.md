# KPIs by funnel stage

Use the block that matches the client's funnel framework (see the
`marketing-funnels` skill). Pick one primary KPI per objective; the rest are
secondary or diagnostic.

## TOFU / MOFU / BOFU
- **TOFU**: impressions, reach, unique visitors, branded search impressions (Search Console), share
  of voice, video views
- **MOFU**: engaged sessions, content downloads, email subscribers, webinar
  registrations, time on site
- **BOFU**: demo requests, free trial signups, quote requests, add-to-cart,
  purchase intent signals

## AARRR (SaaS / product-led)
- **Acquisition**: new signups, organic traffic, paid installs, referral signups
- **Activation**: first-value action rate, onboarding completion, time-to-value
- **Retention**: D7/D30/D90 retention, churn rate, active users
- **Revenue**: ARPU, MRR growth, conversion to paid, expansion revenue
- **Referral**: invites sent, viral coefficient, NPS

## E-commerce funnel
- **Discovery**: sessions, new users, social reach
- **Product view**: product page views, product-view-to-add-to-cart ratio
- **Add to cart**: add-to-cart rate, cart additions
- **Checkout**: checkout start rate, checkout completion rate
- **Purchase**: conversion rate, AOV, revenue per session
- **Repeat purchase**: repeat rate, purchase frequency, time between purchases

## B2B pipeline
- **Lead**: inbound leads, form fills, content downloads
- **MQL**: marketing qualified lead count, MQL-to-SQL rate
- **SQL**: sales accepted leads, pipeline value created
- **Opportunity**: deal velocity, win rate, average deal size
- **Closed won**: revenue, CAC, LTV:CAC ratio

## Lifecycle / retention-heavy
- **Activation**: first purchase, onboarding milestone
- **Retention**: repeat purchase rate, subscription renewal, active days
- **Expansion**: cross-sell rate, upsell revenue, NRR
- **Advocacy**: referral rate, reviews submitted, UGC volume

## Where the values live in TukiGrowth
- Web traffic, sessions, conversion: `get_analytics_summary`
- Store orders, revenue, AOV, repeat rate: `get_store_analytics_summary`,
  `get_ecommerce_stats`
- Paid reach, clicks, spend, CPA, ROAS: `get_ads_account_overview`,
  `list_campaigns`
- Social reach and engagement: `get_social_analytics_summary`
- Email subscribers, opens, clicks: `list_email_reports`
- Industry reference values: `list_benchmark_metrics`
