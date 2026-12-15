# TukiGrowth skills

Import each `marketing-*` bundle in TukiGrowth Super Admin, simulate it with the intended modules and section, then publish the reviewed version. The assistant reads client data through available tools and returns drafts in chat. A supported write goes through approval. The independent `tukigrowth-api` skill is for Claude Code API integrations and stays outside the platform import.

<!-- catalog -->

| Skill | Version | Loading | Evals | Scope |
|---|---|---|---:|---|
| [marketing-action-plan](skills/marketing-action-plan/SKILL.md) | 1.0.0 | on_demand | 4 | Turn agreed initiatives into sequenced tasks, owners, dependencies, deadlines and review checkpoints. Use strategies for direction. |
| [marketing-audience](skills/marketing-audience/SKILL.md) | 1.0.0 | on_demand | 4 | Segment customers, define ICPs and jobs to be done, identify buying roles and prioritize audiences from client evidence. |
| [marketing-brand-voice](skills/marketing-brand-voice/SKILL.md) | 1.2.0 | section | 6 | Infer or define brand voice, tone and vocabulary, or check if a text sounds on-brand. Use copywriting for conversion edits. |
| [marketing-competitors-analysis](skills/marketing-competitors-analysis/SKILL.md) | 1.2.0 | on_demand | 6 | Compare competitors, pricing, messaging and market gaps using registered evidence or supplied material. Use positioning for the client’s own offer. |
| [marketing-content-planning](skills/marketing-content-planning/SKILL.md) | 1.0.0 | on_demand | 4 | Plan editorial calendars, content pillars, cadence and repurposing across channels. Use copywriting to draft individual pieces. |
| [marketing-copywriting](skills/marketing-copywriting/SKILL.md) | 1.2.0 | on_demand | 6 | Write or improve ads, posts, email, landing pages and CTAs for clarity or conversion. Use brand-voice for tone-only reviews. |
| [marketing-experiments](skills/marketing-experiments/SKILL.md) | 1.0.0 | on_demand | 4 | Design and prioritize controlled tests, A/B variants, success thresholds, guardrails and rollout decisions. Use copywriting for creative text. |
| [marketing-funnels](skills/marketing-funnels/SKILL.md) | 1.2.0 | section | 6 | Choose or compare funnel models, map stages and rank conversion bottlenecks by incremental value. Define stages before stage targets. |
| [marketing-metrics](skills/marketing-metrics/SKILL.md) | 1.2.0 | after_tool | 7 | Define and interpret ads, web, search, store, social and email metrics. Check units, attribution and comparability. Explain ROAS, CPA or CTR. |
| [marketing-objective-framework](skills/marketing-objective-framework/SKILL.md) | 1.2.0 | on_demand | 6 | Choose a goal system (SMART, OKR, North Star or KPI tree), alignment, owners and cadence. Use objectives for numeric targets. |
| [marketing-objectives](skills/marketing-objectives/SKILL.md) | 1.2.0 | on_demand | 8 | Set, validate or refine marketing goals with KPI, baseline, feasible target and deadline. Keep the chosen framework. Use objective-framework to select one. |
| [marketing-paid-media](skills/marketing-paid-media/SKILL.md) | 1.0.0 | on_demand | 4 | Audit ad campaigns, pacing, search terms and budget allocation. Diagnose spend efficiency and propose bounded changes with guardrails. |
| [marketing-performance-analysis](skills/marketing-performance-analysis/SKILL.md) | 1.0.0 | on_demand | 4 | Investigate performance changes across channels, isolate drivers and recommend checks. Use metrics for definitions and paid-media for ad allocation. |
| [marketing-positioning](skills/marketing-positioning/SKILL.md) | 1.0.0 | on_demand | 4 | Define a differentiated value proposition, category and reasons to believe for a target segment. Use competitors-analysis for a market comparison. |
| [marketing-reporting](skills/marketing-reporting/SKILL.md) | 1.0.0 | on_demand | 4 | Prepare executive summaries, client updates or recurring performance reports from verified KPIs, decisions and follow-up actions. |
| [marketing-retention](skills/marketing-retention/SKILL.md) | 1.0.0 | on_demand | 4 | Analyze repeat purchases, lifecycle cohorts, churn, reactivation and lifetime value. Account for observation windows and margin. |
| [marketing-strategies](skills/marketing-strategies/SKILL.md) | 1.2.0 | on_demand | 5 | Build, audit or prioritize strategic choices, hypotheses and initiatives. Distinguish strategy from tactics. Use action-plan for task sequencing. |
| [tukigrowth-api](skills/tukigrowth-api/SKILL.md) | 1.2.0 | Claude Code | 4 | Integrate TukiGrowth REST v1, troubleshoot authentication or requests, find endpoint schemas and write curl examples for API clients. |

<!-- /catalog -->

## How skills work together

For a store growth plan, use metrics to check comparability, performance analysis for changes, funnels for bottlenecks, objectives for feasible targets and strategies for tradeoffs. Use experiments for a test or action-plan for scheduling only if requested. For content, choose the audience and position before planning assets. Brand voice checks identity and copywriting produces the text. Reporting summarizes verified outcomes.

The assistant indexes eligible bundles, including after_tool skills. Module matches are alternatives. A section summary appears in its sections and the skill remains loadable elsewhere. The platform caps the index at 30 entries and 3,000 UTF-16 units across lines. Organization skills also consume space. Check the simulator before deployment.

## Development

Use Python 3.11+ with PyYAML. Run from the repository root.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

Edit shared guidance in `scripts/context.md`. Run `python3 scripts/validate.py --sync` to embed it in the independent bundles and refresh the catalog after version, scope or evaluation changes. Keep the opening context paragraph in place. Review the resulting diff. The registry snapshot lists module and tool keys. Check it against a local application checkout with `python3 scripts/validate.py --app ../tukigrowth/application`.

## REST contract

Export the full JSON from the target instance's `/api/docs/spec` without a client filter. Generate the module references with `python3 scripts/api_reference.py spec.json`. Add `--check` for a read-only comparison. The generator validates local component references, groups v1 operations and includes reachable schemas. Review new modules and update links in the API skill before validating. The checked-in snapshot comes from the local application's buildSpec function. CI runs offline.

## Evaluation workflow

Each `evals/evals.json` contains prompts and review rubrics. Keep additional machine checks and simplified mock tool results in `tests/scenarios.json`, keyed by skill and case name. This keeps fixtures intact across TukiGrowth import and export. Mocks are illustrative inputs, not a substitute for integration tests.

1. Run `python3 scripts/evals.py > inputs.json` to export prompts and fixtures without the answer rubric.
2. Run the prompts in an isolated assistant test environment using the supplied results where present. Use simulated writes. Record a JSON object keyed by the exported IDs. Include loaded skills, ordered data and write tool calls (excluding skill loaders), answer, and optional latency and token totals. Keep client traces outside this repository.
3. Run `python3 scripts/evals.py runs.json` to check selected routing, tool and answer assertions, list outstanding rubrics and report medians. Set `review_pass` per case after human review against expected_output. Missing, pending or failed cases give a nonzero exit. Routing counts cover only scenarios with explicit skill assertions.

Example of one record in a capture file:

```json
{
  "marketing-metrics/points": {
    "skills": ["marketing-metrics"],
    "tools": [],
    "answer": "+1 percentage point, +50% relative.",
    "review_pass": true
  }
}
```

With Node 24 and a local TukiGrowth checkout run `node scripts/check_index.mjs ../tukigrowth/application` to test eligibility, visibility and section summaries using the application's TypeScript implementation. The offline CI checks bundle consistency, the static budget, generated references and the scoring code. It does not invoke a model.
