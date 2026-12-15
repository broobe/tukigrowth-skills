---
name: marketing-content-planning
version: 1.1.0
description: >-
  Plan editorial calendars, content pillars, cadence and repurposing across channels from the client's strategy, briefs and past results. Use copywriting to draft individual pieces.
category: content
tags: [content-planning, editorial-calendar, pillars, briefs, content, marketing]
eligibility:
  modules: [content_briefs, planning_rrss, planning_website, email]
loading:
  mode: on_demand
---

# Content Planning

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

## How content is organized in TukiGrowth

Strategy sets objectives, audiences and pillars. A brief plans a piece or a
batch and links to an objective, an initiative and audiences. Social posts,
website pages and newsletters are the pieces; each moves through the
client's own approval workflow. Briefs, posts and pages carry a journey
stage, whose phase is one of awareness, consideration, conversion, retention
or advocacy. Some workspaces work without briefs or initiatives: when the
prompt says so, plan pieces directly under the strategy.

## Read before planning

1. `get_strategy_full`: objectives, audiences and `pillars`. Use the
   client's pillars by name. Propose new ones only when there are none.
2. What is already committed in the period: `list_content_briefs`,
   `list_social_posts` (filter by date range and channel),
   `list_website_content`, `list_emails`. A plan that ignores them double
   books the team.
3. `list_ephemerides` with the month: dates the client already tracks.
   Do not add an event from memory without marking it as unverified.
4. What worked: `get_social_post_performance` to rank past posts by the
   metric that matches the goal, `get_social_analytics_summary` for the
   per-platform picture, `get_search_console_summary` for queries that
   already bring visits, `list_email_reports` for newsletters.
5. `list_client_guidance`: the platform's own list of gaps (pieces without
   audience, journey stages with no content). Use it to justify slots.

Read only what the request needs: a two-week social calendar does not need
email reports.

## Build the calendar

Check coverage first: count planned pieces per pillar and per journey phase
from the rows you read (briefs return `journeyPhase`). A calendar that is
all awareness, or silent on one pillar, is the first thing to fix.

Fit the plan to capacity. Ask for the hours or pieces the team can produce
if the user did not say, and include approval time: a post that needs two
approvals cannot be scheduled for tomorrow. Prefer one core asset reused
with a channel-specific angle over many unrelated pieces. Do not send the
same message to the same audience twice in a week through different
channels without saying why.

Return a table with date or relative week, channel, format, pillar, journey
phase, audience, hook or angle, CTA, owner role and the KPI the piece
answers to. Flag collisions with what is already scheduled. Close with a
review date and the rule for repeating or retiring a theme, tied to the
metric you ranked by.

## Turning the plan into records

The plan is a draft in the chat. Offer the write that fits only when the
user asks to save, and expect one approval per call:

- A planned piece or batch: `create_content_brief` (title, description,
  period such as 2026-12, formats, and the objective, initiative and
  audience IDs you read). It is saved as an idea.
- Drafts from a saved brief: `create_content_from_brief` proposes posts or
  pages with the platform's AI (spends credits); create the approved ones
  with `apply_brief_content_drafts`.
- One post adapted to other channels: `repurpose_social_post`, then
  `apply_repurposed_drafts`.
- A single post or article written in the chat: `create_social_post_draft`
  or `create_website_article_draft`.
- A date on an existing post: `get_social_post_options` first, then
  `update_social_post_planning`. Moving a post to scheduled publishes it to
  the real network at that time: say so before proposing it.

Everything created here is an idea or a draft. Nothing is published by
planning, and there is no write tool for newsletters.
