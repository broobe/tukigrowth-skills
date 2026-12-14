# tukigrowth-skills

Claude Code skills for working with TukiGrowth and digital marketing planning.

## What are skills?

Skills are `SKILL.md` files that Claude Code loads automatically when the conversation context calls for them. Each skill gives Claude specific instructions on how to behave in a particular domain.

## Available skills

### `tukigrowth-api` — v1.0.0

Complete reference for the TukiGrowth REST API v1.

Triggers when the user asks how to consume the API, what endpoints exist, how to authenticate, what fields an endpoint accepts, how to integrate TukiGrowth with external systems, or requests curl examples.

Covers:
- Authentication via `X-API-Key`
- Response format and error codes
- Pagination
- Endpoints by module: Organizations, Clients, Business Context, Strategy, Content, E-commerce, Services, Ads, Email, PR & Speaking, CRM/Leads
- Required and optional fields for each operation (POST / PATCH)

---

### `marketing-funnels` — v1.0.0

Opinionated guidance for selecting and applying marketing funnel frameworks.

Triggers when the user asks which funnel to use, how models differ, how to structure growth, or how to map acquisition, conversion, retention, and revenue.

Covers:
- TOFU/MOFU/BOFU, extended lifecycle funnel, granular purchase funnel
- Flywheel, AARRR, e-commerce funnel, B2B pipeline
- Hybrid models
- Selection factors beyond business type (demand type, buying cycle, current bottleneck, etc.)
- Common anti-patterns

Responds in Spanish by default.

---

### `marketing-strategies` — v1.0.0

Explains the difference between strategy, hypothesis, initiative, and tactic in digital marketing.

Triggers when the user asks about marketing planning, the difference between strategy and tactics, what a growth hypothesis is, or how to organize a digital marketing plan.

Covers:
- The 4 levels of marketing thinking and how they connect
- Structure of a testable hypothesis
- How to trace a tactic back to the strategy
- The most common mistake (confusing a tactic for a strategy)

---

### `marketing-copywriting` — v1.0.0

Validates existing copy or generates new copy from scratch for any marketing context — headlines, landing pages, ads, emails, CTAs, product descriptions, and more.

Triggers when the user wants to check if their copy works, improve it, or create it from zero.

Covers:
- Two modes: VALIDATE (score and rewrite) and GENERATE (from scratch)
- Copy brief with ICP, awareness stage, brand voice, objections
- 6-dimension scoring (Clarity, Persuasion, Specificity, Emotion, Action, Alignment)
- Headline generation using PAS, Before-After-Bridge, Specific Outcome, Fear Reversal, Identity-Based frameworks
- CTA generation with first-person voice and risk reduction
- Cross-skill integration with `marketing-brand-voice` and `marketing-competitors-analysis`

---

### `marketing-brand-voice` — v1.0.0

Analyzes, builds, or validates a brand voice from existing content or from scratch.

Triggers when the user wants to document their brand voice, define it from scratch, or check if specific copy is on-brand.

Covers:
- Three modes: ANALYZE (extract from URLs), BUILD (interview-based), VALIDATE (check copy against guide)
- ICP-anchored voice definition
- 4-dimension scoring (Formal/Casual, Serious/Playful, Technical/Simple, Reserved/Bold)
- Personality archetype identification
- Vocabulary fingerprint and tone-by-context mapping
- Generates a `BRAND-VOICE.md` deliverable
- Cross-skill integration with `marketing-copywriting` and `marketing-competitors-analysis`

---

### `marketing-competitors-analysis` — v1.0.0

Identifies competitors and produces actionable competitive intelligence at three depth levels.

Triggers when the user wants to understand the competitive landscape, find differentiation opportunities, or benchmark against competitors.

Covers:
- Three levels: QUICK (3 competitors, in-chat), STANDARD (5–7, report), DEEP (full intelligence)
- Competitor identification across direct, indirect, and aspirational tiers
- Messaging and positioning analysis
- Pricing and feature comparison
- Content and SEO gap analysis
- Review mining and switching narratives (DEEP)
- Differentiation strategy with positioning recommendations
- Generates `COMPETITOR-REPORT.md` (STANDARD/DEEP)
- Cross-skill integration with `marketing-copywriting` and `marketing-brand-voice`

---

## Skills in the TukiGrowth assistant

From version 1.1.0, the marketing skills target TukiGrowth's in-app assistant. They are imported from this repository in Super Admin and published per version. They read the client's data through the assistant's tools instead of fetching websites or local files. They save nothing themselves: where TukiGrowth has a write tool (briefs, social post drafts, website article drafts, tasks), the user approves the call in the chat.

TukiGrowth keys in the frontmatter:

| Key | Meaning |
|-----|---------|
| `category` | metrics, strategy, objectives, content, paid_media, email, seo_web, ecommerce, brand, promotions |
| `tags` | Free lowercase tags |
| `eligibility` | `modules` (any of the client's modules), `levels` (user experience level), `sections` (assistant sections); empty means every client |
| `loading` | `mode`: `on_demand` (the assistant loads it from the index), `section` (suggested in `eligibility.sections`, needs `sectionSummary`), `after_tool` (attached after the tools in `afterTools`), `always` |

Keep `description` under about 260 characters: the assistant's skill index holds 3,000 characters for every eligible skill, and a skill that does not fit is invisible to it. Put extra trigger phrases in the evals.

Every skill ships `evals/evals.json` (`id`, `name`, `prompt`, `expected_output`). `tukigrowth-api` stays a Claude Code skill for API clients and is not imported.

| Skill (key) | Directory | Category | Loading |
|-------------|-----------|----------|---------|
| `marketing-objectives` | `marketing-objectives` | objectives | on demand, strategy module |
| `marketing-objective-framework` | `marketing-objective-framework` | objectives | on demand, strategy module |
| `marketing-funnels` | `marketing-funnels` | strategy | section (strategy) |
| `marketing-strategies` | `marketing-strategies` | strategy | on demand |
| `marketing-copywriting` | `marketing-copywriting` | content | on demand, content, ads or email modules |
| `marketing-brand-voice` | `marketing-brand-voice` | brand | section (business context, brand manual) |
| `marketing-competitors-analysis` | `marketing-competitors-analysis` | strategy | on demand, market insights module |
| `marketing-metrics` | `marketing-metrics` | metrics | after the analytics, ads, store, social and email tools |

---

## Repository structure

```
skills/
  <skill>/
    SKILL.md
    references/   # optional, read with read_skill_file
    evals/evals.json
```

## Usage

To use these skills in Claude Code, add the skills directory to your `settings.json`:

```json
{
  "skillsDirectories": ["/path/to/tukigrowth-skills/skills"]
}
```

Or add this repository as a skills source in your project configuration.
