# TukiGrowth skills

Import each `marketing-*` bundle in TukiGrowth Super Admin, simulate it with the intended modules and section, then publish the reviewed version. The assistant reads client data through available tools and returns drafts in chat. A supported write goes through approval. The independent `tukigrowth-api` skill is for Claude Code API integrations and stays outside the platform import.

<!-- catalog -->

| Skill | Version | Loading | Evals | Scope |
|---|---|---|---:|---|
| [marketing-audience](skills/marketing-audience/SKILL.md) | 1.1.0 | on_demand | 6 | Segment customers, define ICPs and jobs to be done, identify buying roles and prioritize the client's saved audiences and pain points from evidence. |
| [marketing-brand-voice](skills/marketing-brand-voice/SKILL.md) | 1.3.0 | section | 8 | Infer or define brand voice, tone and vocabulary, or check if a text sounds on-brand. Use copywriting for conversion edits. |
| [marketing-competitors-analysis](skills/marketing-competitors-analysis/SKILL.md) | 2.0.0 | on_demand | 12 | Compare competitors, pricing, messaging and market gaps from registered evidence, and define the client's positioning: value proposition, category and reasons to believe. |
| [marketing-content-planning](skills/marketing-content-planning/SKILL.md) | 1.1.0 | on_demand | 7 | Plan editorial calendars, content pillars, cadence and repurposing across channels from the client's strategy, briefs and past results. Use copywriting to draft individual pieces. |
| [marketing-copywriting](skills/marketing-copywriting/SKILL.md) | 1.3.0 | on_demand | 7 | Write or improve ads, posts, email, landing pages and CTAs for clarity or conversion. Use brand-voice for tone-only reviews. |
| [marketing-funnels](skills/marketing-funnels/SKILL.md) | 1.3.0 | section | 7 | Choose or compare funnel models, map stages and rank conversion bottlenecks by incremental value. Define stages before stage targets. |
| [marketing-metrics](skills/marketing-metrics/SKILL.md) | 1.2.1 | after_tool | 7 | Define and interpret ads, web, search, store, social and email metrics. Check units, attribution and comparability. Explain ROAS, CPA or CTR. |
| [marketing-objectives](skills/marketing-objectives/SKILL.md) | 2.0.0 | on_demand | 15 | Set, validate or refine marketing goals with KPI, baseline, feasible target and deadline, or choose the goal system (SMART, OKR, North Star, KPI tree) that fits the client's team. |
| [marketing-paid-media](skills/marketing-paid-media/SKILL.md) | 1.1.0 | on_demand | 4 | Audit ad campaigns, pacing, search terms and budget allocation. Diagnose spend efficiency and propose bounded changes with guardrails. |
| [marketing-performance-analysis](skills/marketing-performance-analysis/SKILL.md) | 1.1.0 | on_demand | 11 | Investigate why a metric changed across web, store, ads, search, social or email, and analyze repeat purchase, churn and renewals. Use metrics for definitions and paid-media for budget changes. |
| [marketing-reporting](skills/marketing-reporting/SKILL.md) | 1.1.0 | on_demand | 6 | Prepare executive summaries, client updates or recurring performance reports from the figures TukiGrowth returns, with targets, decisions and follow-up actions. |
| [marketing-strategies](skills/marketing-strategies/SKILL.md) | 2.0.0 | on_demand | 16 | Build, audit or prioritize a client's strategy, hypotheses and initiatives, design a test, or turn agreed work into a sequenced task plan. Distinguishes strategy from tactics. |
| [tukigrowth-api](skills/tukigrowth-api/SKILL.md) | 1.2.0 | Claude Code | 4 | Integrate TukiGrowth REST v1, troubleshoot authentication or requests, find endpoint schemas and write curl examples for API clients. |

<!-- /catalog -->

## How skills work together

For a store growth plan, use metrics to check comparability, performance analysis for changes and repeat purchase, funnels for bottlenecks, objectives for feasible targets and the goal system, and strategies for tradeoffs, test design and task plans. For content, choose the audience and the position (competitors-analysis) before planning assets. Brand voice checks identity and copywriting produces the text. Reporting summarizes verified outcomes.

Each skill names the TukiGrowth tools that feed it and the record fields its output maps to. When the assistant's tool catalog changes, refresh `scripts/registry.json` and review the skills that mention the affected tools.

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
