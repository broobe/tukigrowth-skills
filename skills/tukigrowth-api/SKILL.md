---
name: tukigrowth-api
version: 1.2.0
description: >-
  Integrate TukiGrowth REST v1, troubleshoot authentication or requests,
  find endpoint schemas and write curl examples for API clients.
---

# TukiGrowth REST v1

Use the target instance's unfiltered `/api/docs/spec` or `/api/docs` for the
current contract. A client-filtered spec can omit disabled modules. For
offline assistance use the generated snapshot below and identify it as such.
Confirm the method, full path, path and query parameters, requestBody and
response status. Search the selected file for the operation heading, then
follow each `#/components/...` heading within that file. Required fields
come from the schema's required list. PATCH only intended changes.

## Authentication and examples

Create a key under Settings → API Keys. Use an environment variable for it
and the instance origin without a trailing slash for TUKIGROWTH_URL.
Never request a secret in chat. Provide examples without executing writes.

```bash
curl "$TUKIGROWTH_URL/api/v1/organizations" \
  -H "X-API-Key: $TUKIGROWTH_KEY"

curl -X POST "$TUKIGROWTH_URL/api/v1/organizations/$ORG_ID/clients" \
  -H "X-API-Key: $TUKIGROWTH_KEY" -H "Content-Type: application/json" \
  -d '{"name":"Example Brand","slug":"example-brand","businessType":"services"}'
```

Use returned opaque IDs. Read the operation's data envelope and pagination
parameters before iterating. Check page and limit support per operation.
On 400 inspect fields and types, on 401 check key status, on 403 check
permissions and enabled modules, on 404 verify IDs and scope, on 409 check
existing records. For an ambiguous write failure verify state before retrying.

## Module references

- `references/ads.md` for ads
- `references/business-context.md` for business context
- `references/clients.md` for clients
- `references/content.md` for content
- `references/crm.md` for crm
- `references/ecommerce.md` for ecommerce
- `references/email.md` for email
- `references/market-insights.md` for market insights
- `references/organizations.md` for organizations
- `references/pr-speaking.md` for pr speaking
- `references/services.md` for services
- `references/strategy.md` for strategy
- `references/tasks.md` for tasks

Organizations includes org membership and activity. Clients includes client
membership, comments and modules. Business context includes brand, offers
and portfolio. Strategy includes journey frameworks. Content includes briefs,
social, website, references and assets. CRM includes leads.
