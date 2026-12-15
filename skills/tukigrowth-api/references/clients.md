<!-- Generated from OpenAPI by scripts/api_reference.py -->
# clients

## GET /api/v1/organizations/{orgId}/clients

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"query","name":"status","schema":{"enum":["active","paused","archived"],"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Client"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de clientes"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar clientes","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateClientRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Cliente creado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear cliente","tags":["Clients"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Cliente eliminado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar cliente","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Client"}},"type":"object"}}},"description":"Cliente con módulos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener cliente","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateClientRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Cliente actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar cliente","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/activity

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ActivityLog"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Actividad del cliente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar actividad del cliente","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"tableName","schema":{"type":"string"}},{"in":"query","name":"recordId","schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios del cliente","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateCommentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/comments/mentions

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}},{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"description":"Profile id of the mentioned user (admin/owner scope)","in":"query","name":"mentionedUserId","schema":{"type":"string"}},{"description":"Profile id of the user who mentioned","in":"query","name":"mentionedBy","schema":{"type":"string"}},{"description":"Epoch ms (inclusive)","in":"query","name":"fromDate","schema":{"type":"integer"}},{"description":"Epoch ms (inclusive)","in":"query","name":"toDate","schema":{"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"createdAt":{"type":"integer"},"mentionedBy":{"description":"Same as triggeredByUserId","type":"string"},"mentionedUserId":{"description":"Same as recipientId","type":"string"},"readAt":{"type":"integer"},"recordId":{"type":"string"},"tableName":{"type":"string"},"title":{"type":"string"},"triggeredByName":{"type":"string"},"triggeredByUserId":{"type":"string"},"type":{"enum":["mention"],"type":"string"}},"type":"object"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Menciones en comentarios"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Buscar menciones en comentarios","tags":["Clients"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/comments/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario eliminado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar comentario","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/comments/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateCommentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar comentario","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/comments/{id}/resolve

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/ResolveCommentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario resuelto"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Resolver comentario","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/members

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ClientMember"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Miembros del cliente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar miembros del cliente","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/members

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateClientMemberRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Miembro agregado al cliente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Agregar miembro al cliente","tags":["Clients"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/members/{memberId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"memberId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Miembro eliminado del cliente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar miembro del cliente","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/members/{memberId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"memberId","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateClientMemberRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Rol del miembro actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar rol del miembro del cliente","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/modules

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Module"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Módulos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar módulos del cliente","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/modules

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/ToggleModuleRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Módulo actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Habilitar / deshabilitar módulo","tags":["Clients"]}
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

## #/components/schemas/ActivityLog

```json
{"properties":{"_id":{"type":"string"},"action":{"type":"string"},"clientId":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"meta":{},"organizationId":{"type":"string"},"recordId":{"nullable":true,"type":"string"},"tableName":{"nullable":true,"type":"string"},"userId":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Client

```json
{"properties":{"_id":{"type":"string"},"businessType":{"enum":["ecommerce","services","hybrid","local_business","media_brand","saas","personal_branding","institutional","other"],"type":"string"},"channels":{"items":{"type":"string"},"type":"array"},"createdAt":{"type":"integer"},"entityType":{"enum":["company","organization","community","person"],"nullable":true,"type":"string"},"name":{"type":"string"},"primaryLanguage":{"type":"string"},"slug":{"type":"string"},"status":{"enum":["active","paused","archived"],"type":"string"},"timezone":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/ClientMember

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"memberType":{"enum":["internal","client","vendor"],"nullable":true,"type":"string"},"role":{"nullable":true,"type":"string"},"roleOverride":{"nullable":true,"type":"string"},"status":{"enum":["active","invited","suspended"],"nullable":true,"type":"string"},"updatedAt":{"type":"integer"},"userId":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Comment

```json
{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"isResolved":{"type":"boolean"},"parentId":{"nullable":true,"type":"string"},"recordId":{"type":"string"},"tableName":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/CreateClientMemberRequest

```json
{"properties":{"email":{"format":"email","type":"string"},"memberType":{"enum":["internal","client","vendor"],"type":"string"},"role":{"enum":["admin","editor","approver","commenter","viewer"],"type":"string"},"roleOverride":{"enum":["admin","editor","approver","commenter","viewer"],"type":"string"}},"required":["email"],"type":"object"}
```

## #/components/schemas/CreateClientRequest

```json
{"properties":{"businessType":{"enum":["ecommerce","services","hybrid","local_business","media_brand","saas","personal_branding","institutional","other"],"type":"string"},"channels":{"items":{"type":"string"},"type":"array"},"entityType":{"enum":["company","organization","community","person"],"type":"string"},"name":{"type":"string"},"primaryLanguage":{"default":"es","type":"string"},"slug":{"type":"string"},"timezone":{"default":"UTC","type":"string"},"websiteUrl":{"nullable":true,"type":"string"}},"required":["name","slug","businessType"],"type":"object"}
```

## #/components/schemas/CreateCommentRequest

```json
{"properties":{"body":{"type":"string"},"parentId":{"type":"string"},"recordId":{"type":"string"},"tableName":{"type":"string"}},"required":["tableName","recordId","body"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Module

```json
{"properties":{"_id":{"type":"string"},"disabledAt":{"nullable":true,"type":"integer"},"enabledAt":{"nullable":true,"type":"integer"},"featureId":{"description":"Feature ID of the frozen catalog (D34); accepted wherever moduleName is.","enum":["brand_profile","strategy","content_briefs","social_media","website","ephemerides","assets","library","ecommerce","contracts","ads","email","authority","crm","prospecting","analytics","market_insights","tasks","ai_assistant","ai_agents"],"type":"string"},"isEnabled":{"type":"boolean"},"moduleName":{"description":"Stored module key.","enum":["business_context","strategy","content_briefs","planning_rrss","planning_website","planning_ephemerides","content_assets","reference_content","ecommerce","services","ads","email","pr_speaking","leads","prospecting","analytics","market_insights","tasks","ai_assistant","ai_agents"],"type":"string"}},"type":"object"}
```

## #/components/schemas/ResolveCommentRequest

```json
{"properties":{"isResolved":{"type":"boolean"}},"required":["isResolved"],"type":"object"}
```

## #/components/schemas/ToggleModuleRequest

```json
{"properties":{"enabled":{"type":"boolean"},"moduleName":{"description":"Stored module key or its feature ID (for example `planning_rrss` or `social_media`).","enum":["business_context","strategy","content_briefs","planning_rrss","planning_website","planning_ephemerides","content_assets","reference_content","ecommerce","services","ads","email","pr_speaking","leads","prospecting","analytics","market_insights","tasks","ai_assistant","ai_agents","brand_profile","social_media","website","ephemerides","assets","library","contracts","authority","crm"],"type":"string"},"reason":{"nullable":true,"type":"string"}},"required":["moduleName","enabled"],"type":"object"}
```

## #/components/schemas/UpdateClientMemberRequest

```json
{"properties":{"memberType":{"enum":["internal","client","vendor"],"nullable":true,"type":"string"},"role":{"enum":["admin","editor","approver","commenter","viewer"],"nullable":true,"type":"string"},"roleOverride":{"enum":["admin","editor","approver","commenter","viewer"],"nullable":true,"type":"string"},"status":{"enum":["active","invited","suspended"],"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateClientRequest

```json
{"properties":{"businessType":{"enum":["ecommerce","services","hybrid","local_business","media_brand","saas","personal_branding","institutional","other"],"type":"string"},"channels":{"items":{"type":"string"},"type":"array"},"entityType":{"enum":["company","organization","community","person"],"type":"string"},"name":{"type":"string"},"primaryLanguage":{"type":"string"},"status":{"enum":["active","paused","archived"],"type":"string"},"timezone":{"type":"string"},"websiteUrl":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateCommentRequest

```json
{"properties":{"body":{"type":"string"},"isResolved":{"type":"boolean"}},"type":"object"}
```
