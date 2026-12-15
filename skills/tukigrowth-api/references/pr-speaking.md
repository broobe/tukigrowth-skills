<!-- Generated from OpenAPI by scripts/api_reference.py -->
# pr-speaking

## GET /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"stage","schema":{"enum":["idea","researching","pitched","in_conversation","confirmed","published_or_delivered","repurposed","closed"],"type":"string"}},{"in":"query","name":"type","schema":{"enum":["podcast","event","media","webinar","live","other"],"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/PrOpportunity"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de oportunidades de authority"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Listar oportunidades de authority","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreatePrOpportunityRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Oportunidad creada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Crear oportunidad de authority","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/bulk

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityBulkRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción masiva ejecutada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_BULK_IDS_REQUIRED","PR_BULK_UNSUPPORTED_ACTION","PR_BULK_STAGE_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Acciones masivas sobre oportunidades PR","tags":["Authority"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Oportunidad eliminada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Eliminar oportunidad de authority","tags":["Authority"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/PrOpportunity"}},"type":"object"}}},"description":"Oportunidad encontrada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Obtener oportunidad de authority","tags":["Authority"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdatePrOpportunityRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Oportunidad actualizada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Actualizar oportunidad de authority","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/archive

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Oportunidad archivada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Archivar oportunidad PR","tags":["Authority"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/assets

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityLinkAssetsRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Assets desvinculados"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_LINK_ASSET_IDS_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Desvincular assets de una oportunidad PR","tags":["Authority"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/assets

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunity"}}},"description":"Assets vinculados"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Listar assets vinculados a una oportunidad PR","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/assets

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityLinkAssetsRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Assets vinculados"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_LINK_ASSET_IDS_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Vincular assets a una oportunidad PR","tags":["Authority"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/contacts

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityLinkContactsRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contactos desvinculados"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_LINK_CONTACT_IDS_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Desvincular contactos de una oportunidad PR","tags":["Authority"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/contacts

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunity"}}},"description":"Contactos vinculados"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Listar contactos vinculados a una oportunidad PR","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/contacts

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityLinkContactsRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contactos vinculados"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_LINK_CONTACT_IDS_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Vincular contactos a una oportunidad PR","tags":["Authority"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/content

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityLinkContentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contenido desvinculado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_LINK_CONTENT_TYPE_INVALID","PR_LINK_CONTENT_IDS_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Desvincular contenido de una oportunidad PR","tags":["Authority"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/content

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunity"}}},"description":"Contenido vinculado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Listar contenido vinculado a una oportunidad PR","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/links/content

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/PrOpportunityLinkContentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contenido vinculado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos","x-error-codes":["INVALID_JSON_BODY","PR_LINK_CONTENT_TYPE_INVALID","PR_LINK_CONTENT_IDS_REQUIRED"]},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Vincular contenido a una oportunidad PR","tags":["Authority"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/pr-speaking/opportunities/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Oportunidad restaurada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente","x-error-codes":["API_KEY_INVALID_OR_MISSING"]},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado","x-error-codes":["PR_OPPORTUNITY_NOT_FOUND"]}},"summary":"Restaurar oportunidad PR","tags":["Authority"]}
```

## #/components/parameters/clientId

```json
{"description":"ID del cliente","in":"path","name":"clientId","required":true,"schema":{"type":"string"}}
```

## #/components/parameters/orgId

```json
{"description":"ID de la organización","in":"path","name":"orgId","required":true,"schema":{"type":"string"}}
```

## #/components/parameters/resourceId

```json
{"description":"ID del recurso","in":"path","name":"id","required":true,"schema":{"type":"string"}}
```

## #/components/schemas/CreatePrOpportunityRequest

```json
{"properties":{"amplificationStatus":{"enum":["not_started","in_progress","completed"],"type":"string"},"assetIds":{"items":{"type":"string"},"type":"array"},"audienceSizeEstimate":{"type":"number"},"authorityLevel":{"enum":["low","medium","high","top"],"type":"string"},"companyIds":{"items":{"type":"string"},"type":"array"},"contactIds":{"items":{"type":"string"},"type":"array"},"fitScore":{"type":"number"},"isArchived":{"type":"boolean"},"linkedBriefIds":{"items":{"type":"string"},"type":"array"},"linkedSocialIds":{"items":{"type":"string"},"type":"array"},"linkedWebsiteIds":{"items":{"type":"string"},"type":"array"},"notes":{"type":"string"},"opportunityDate":{"type":"integer"},"outcomeNotes":{"type":"string"},"ownerId":{"type":"string"},"platform":{"type":"string"},"primaryContact":{"type":"string"},"primaryCta":{"type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"scheduledAt":{"type":"integer"},"stage":{"enum":["idea","researching","pitched","in_conversation","confirmed","published_or_delivered","repurposed","closed"],"type":"string"},"targetAudienceMatch":{"type":"number"},"title":{"type":"string"},"topicAngle":{"type":"string"},"type":{"enum":["podcast","event","media","webinar","live","other"],"type":"string"}},"required":["title","type","priority"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/PrOpportunity

```json
{"properties":{"_id":{"type":"string"},"amplificationStatus":{"enum":["not_started","in_progress","completed"],"nullable":true,"type":"string"},"assetIds":{"items":{"type":"string"},"type":"array"},"audienceSizeEstimate":{"nullable":true,"type":"number"},"authorityLevel":{"enum":["low","medium","high","top"],"type":"string"},"clientId":{"type":"string"},"companyIds":{"items":{"type":"string"},"type":"array"},"contactIds":{"items":{"type":"string"},"type":"array"},"createdAt":{"type":"integer"},"fitScore":{"type":"number"},"isArchived":{"nullable":true,"type":"boolean"},"linkedBriefIds":{"items":{"type":"string"},"type":"array"},"linkedSocialIds":{"items":{"type":"string"},"type":"array"},"linkedWebsiteIds":{"items":{"type":"string"},"type":"array"},"notes":{"nullable":true,"type":"string"},"opportunityDate":{"nullable":true,"type":"integer"},"outcomeNotes":{"nullable":true,"type":"string"},"ownerId":{"nullable":true,"type":"string"},"platform":{"nullable":true,"type":"string"},"primaryContact":{"nullable":true,"type":"string"},"primaryCta":{"nullable":true,"type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"publishedAt":{"nullable":true,"type":"integer"},"scheduledAt":{"nullable":true,"type":"integer"},"stage":{"enum":["idea","researching","pitched","in_conversation","confirmed","published_or_delivered","repurposed","closed"],"type":"string"},"targetAudienceMatch":{"type":"number"},"title":{"type":"string"},"topicAngle":{"nullable":true,"type":"string"},"type":{"enum":["podcast","event","media","webinar","live","other"],"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/PrOpportunityBulkRequest

```json
{"properties":{"action":{"enum":["move_stage"],"type":"string"},"ids":{"items":{"type":"string"},"type":"array"},"stage":{"enum":["idea","researching","pitched","in_conversation","confirmed","published_or_delivered","repurposed","closed"],"type":"string"}},"required":["action","ids","stage"],"type":"object"}
```

## #/components/schemas/PrOpportunityLinkAssetsRequest

```json
{"properties":{"assetId":{"type":"string"},"assetIds":{"items":{"type":"string"},"type":"array"}},"type":"object"}
```

## #/components/schemas/PrOpportunityLinkContactsRequest

```json
{"properties":{"contactId":{"type":"string"},"contactIds":{"items":{"type":"string"},"type":"array"}},"type":"object"}
```

## #/components/schemas/PrOpportunityLinkContentRequest

```json
{"properties":{"contentType":{"enum":["brief","social","website"],"type":"string"},"id":{"type":"string"},"ids":{"items":{"type":"string"},"type":"array"}},"required":["contentType"],"type":"object"}
```

## #/components/schemas/UpdatePrOpportunityRequest

```json
{"properties":{"amplificationStatus":{"enum":["not_started","in_progress","completed"],"type":"string"},"assetIds":{"items":{"type":"string"},"type":"array"},"audienceSizeEstimate":{"type":"number"},"authorityLevel":{"enum":["low","medium","high","top"],"type":"string"},"companyIds":{"items":{"type":"string"},"type":"array"},"contactIds":{"items":{"type":"string"},"type":"array"},"fitScore":{"type":"number"},"isArchived":{"type":"boolean"},"linkedBriefIds":{"items":{"type":"string"},"type":"array"},"linkedSocialIds":{"items":{"type":"string"},"type":"array"},"linkedWebsiteIds":{"items":{"type":"string"},"type":"array"},"notes":{"type":"string"},"opportunityDate":{"type":"integer"},"outcomeNotes":{"type":"string"},"ownerId":{"type":"string"},"platform":{"type":"string"},"primaryContact":{"type":"string"},"primaryCta":{"type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"publishedAt":{"type":"integer"},"scheduledAt":{"type":"integer"},"stage":{"enum":["idea","researching","pitched","in_conversation","confirmed","published_or_delivered","repurposed","closed"],"type":"string"},"targetAudienceMatch":{"type":"number"},"title":{"type":"string"},"topicAngle":{"type":"string"},"type":{"enum":["podcast","event","media","webinar","live","other"],"type":"string"}},"type":"object"}
```
