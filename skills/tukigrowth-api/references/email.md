<!-- Generated from OpenAPI by scripts/api_reference.py -->
# email

## GET /api/v1/organizations/{orgId}/clients/{clientId}/email/newsletters

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Newsletter"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Newsletters"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Newsletters","tags":["Email"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/email/newsletters

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateNewsletterRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Newsletter creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Newsletter","tags":["Email"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/email/newsletters/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Newsletter eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Newsletter","tags":["Email"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/email/newsletters/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Newsletter"}},"type":"object"}}},"description":"Newsletter encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Newsletter","tags":["Email"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/email/newsletters/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateNewsletterRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Newsletter actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Newsletter","tags":["Email"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/email/reports

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/EmailReport"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Reportes Email"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Reportes Email","tags":["Email"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/email/reports

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateEmailReportRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reportes Emai creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Reportes Emai","tags":["Email"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/email/reports/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reportes Emai eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Reportes Emai","tags":["Email"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/email/reports/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/EmailReport"}},"type":"object"}}},"description":"Reportes Emai encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Reportes Emai","tags":["Email"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/email/reports/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateEmailReportRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reportes Emai actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Reportes Emai","tags":["Email"]}
```

## #/components/schemas/CreateEmailReportRequest

```json
{"properties":{"bouncesHard":{"type":"integer"},"bouncesSoft":{"type":"integer"},"clicks":{"type":"integer"},"delivered":{"type":"integer"},"newsletterId":{"type":"string"},"opens":{"type":"integer"},"providerCampaignId":{"type":"string"},"sent":{"type":"integer"},"sentAt":{"type":"integer"},"uniqueClicks":{"type":"integer"},"uniqueOpens":{"type":"integer"},"unsubscribes":{"type":"integer"}},"required":["sent","delivered","opens","uniqueOpens","clicks","uniqueClicks","bouncesSoft","bouncesHard","unsubscribes"],"type":"object"}
```

## #/components/schemas/CreateNewsletterRequest

```json
{"properties":{"designUrl":{"type":"string"},"providerCampaignId":{"type":"string"},"scheduledFor":{"type":"integer"},"status":{"enum":["draft","scheduled","sent","cancelled"],"type":"string"},"subject":{"type":"string"}},"required":["subject","status"],"type":"object"}
```

## #/components/schemas/EmailReport

```json
{"properties":{"_id":{"type":"string"},"bouncesHard":{"type":"integer"},"bouncesSoft":{"type":"integer"},"clicks":{"type":"integer"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"delivered":{"type":"integer"},"newsletterId":{"nullable":true,"type":"string"},"opens":{"type":"integer"},"providerCampaignId":{"nullable":true,"type":"string"},"sent":{"type":"integer"},"sentAt":{"nullable":true,"type":"integer"},"uniqueClicks":{"type":"integer"},"uniqueOpens":{"type":"integer"},"unsubscribes":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Newsletter

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"designUrl":{"nullable":true,"type":"string"},"providerCampaignId":{"nullable":true,"type":"string"},"scheduledFor":{"nullable":true,"type":"integer"},"status":{"enum":["draft","scheduled","sent","cancelled"],"type":"string"},"subject":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateEmailReportRequest

```json
{"properties":{"bouncesHard":{"type":"integer"},"bouncesSoft":{"type":"integer"},"clicks":{"type":"integer"},"delivered":{"type":"integer"},"newsletterId":{"type":"string"},"opens":{"type":"integer"},"providerCampaignId":{"type":"string"},"sent":{"type":"integer"},"sentAt":{"type":"integer"},"uniqueClicks":{"type":"integer"},"uniqueOpens":{"type":"integer"},"unsubscribes":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateNewsletterRequest

```json
{"properties":{"designUrl":{"type":"string"},"providerCampaignId":{"type":"string"},"scheduledFor":{"type":"integer"},"status":{"enum":["draft","scheduled","sent","cancelled"],"type":"string"},"subject":{"type":"string"}},"type":"object"}
```
