---
name: marketing-strategies
version: 2.0.0
description: >-
  Build, audit or prioritize a client's strategy, hypotheses and initiatives, design a test, or turn agreed work into a sequenced task plan. Distinguishes strategy from tactics.
category: strategy
tags:
  - strategy
  - tactics
  - hypothesis
  - initiatives
  - experiments
  - action-plan
  - prioritization
  - planning
eligibility:
  modules: [strategy, tasks]
loading:
  mode: on_demand
---

# Strategy, Initiatives and Plans

For a general concept, answer directly without reading client data. For
client work, read only the sources the decision needs and reuse results
already in this conversation for the same client and period.

## The levels, and where each lives in TukiGrowth

| Level | Answers | In TukiGrowth |
|---|---|---|
| Strategy | Who we serve, with what advantage, and what we choose not to do | The primary strategy (`get_strategy_full`): summary, problem statement, approach, rationale, positioning, primary offer, channels, budget estimate, review cadence and success criteria, plus its objectives, audiences and pillars |
| Hypothesis | Why a bet should work | No record of its own: the strategy's rationale, or an initiative's summary and success criteria |
| Initiative | A time-boxed bet with a goal | `list_initiatives`: name, summary, status, period, success criteria, primary channel, target journey phases, linked objectives and audiences |
| Tactic | The executable piece | Briefs, social posts, website pages, newsletters, ad campaigns and tasks |

Quick test: a platform or an action ("do TikTok") is a tactic; a belief
about cause and effect is a hypothesis; a time-boxed effort with a goal is
an initiative; a segment, an advantage and a deliberate choice is a
strategy. A target alone ("100 sales this year") is none of them.

Some workspaces work without initiatives. When the prompt says so, map
tactics directly to objectives and do not propose initiatives.

Pick the smallest mode that answers the request.

## Explain

Reframe the user's own example at the right level and build the levels that
are missing above or below it. Use their industry, not a stock example.

## Audit the client's plan

Read `get_strategy_full`, then `list_initiatives`, then only the tactic
lists that matter (`list_content_briefs`, `list_social_posts`,
`list_campaigns`, `list_emails`, `list_tasks`). Trace each item upward and
report the breaks by their real names:

- objectives with no initiative or content working toward them;
- initiatives with no linked objective, no success criteria or a period
  that already ended while still active;
- briefs and campaigns linked to nothing;
- pillars or journey phases with no work.

If a level is empty, say so and help draft it. Do not invent objectives.

## Build or prioritize

To build: state the business problem, the priority segment, the advantage,
the alternatives deliberately left out, the hypothesis, the success metric
and the rule for changing course. Present the result in the fields of the
strategy record (problem statement, approach, rationale, positioning,
primary offer, primary and secondary channels, period, review cadence,
success criteria) so the team can load it as is.

To prioritize: compare expected incremental value, strength of evidence,
effort, dependencies and the people available. Name what gets deferred and
what would reverse the ranking. When evidence is weak, prefer a small
reversible test over a large commitment.

Write a hypothesis as "We believe [change] will produce [effect on a
metric] for [audience] because [mechanism]", with the baseline and its
source, the threshold that counts as success, a guardrail metric, the
evaluation window and what happens on success, failure or an unclear
result.

## Design a test

Take the baseline from the client's data, not from the user's memory:
`get_analytics_summary`, `get_store_analytics_summary`,
`get_live_item_results` or `list_email_reports`. If the outcome cannot be
measured today, fixing tracking is the first test.

Define control and treatment, what is randomized (visitor, account, send),
one primary metric with its denominator, the smallest effect worth acting
on, and guardrails such as margin, refunds or unsubscribes. Estimate
duration from the eligible volume the tools show, and include conversion
lag and a full weekly cycle. State every assumption behind a sample size;
without baseline, effect, power and significance there is no number to
give. With too little traffic, say so and propose a larger change, a longer
window or a qualitative study.

Decide the stopping rule in advance. An early lead in a fixed-length test
is not a result. Check that the split matched the plan and that people did
not see both variants. A before-and-after comparison shows timing, not
cause. TukiGrowth does not run A/B tests: the test runs in the ad platform,
the email tool or the site, and the plan is recorded as an initiative.

## Turn agreed work into a task plan

Check `list_tasks` for existing work first. Work backward from the
deadline: tracking and access, then production, review, launch, measurement
and a decision checkpoint. Compare the hours with the capacity the user
gives, defer the lower-value work and show any delay that remains.

For each task give deliverable, acceptance criterion, owner or role,
estimate, prerequisite and due date. A TukiGrowth task stores title,
description, priority, due date, assignee and category: the acceptance
criterion, estimate and prerequisite go in the description.

Create tasks only when asked. Read `get_task_options` for assignable
people and `list_task_categories` for categories. Each `create_task` call
creates one task and needs its own approval, so confirm the list first. If
the user declines, leave the tasks in the chat and stop. If a creation
fails or times out, check `list_tasks` before retrying, and report created,
pending and failed tasks apart. Move an existing task with
`update_task_status`.

## Saving the rest

There is no write tool for strategies, objectives or initiatives: give them
ready to copy into Strategy, or offer a task so the team loads them. A
brief can be saved with `create_content_brief`. For targets and baselines
use marketing-objectives.
