<!-- Generated from OpenAPI by scripts/api_reference.py -->
# strategy

## GET /api/v1/organizations/{orgId}/clients/{clientId}/journey-framework

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ClientJourneyFramework"}},"type":"object"}}},"description":"Framework de journey del cliente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener el framework de journey (funnel) del cliente","tags":["Clients"]}
```

## PUT /api/v1/organizations/{orgId}/clients/{clientId}/journey-framework

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/SetClientJourneyFrameworkRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Framework de journey actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Cambiar el framework de journey (funnel) del cliente","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Audience"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Audiencias"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Audiencias","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateAudienceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Audiencia creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Audiencia","tags":["Strategy"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Audiencia eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Audiencia","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Audience"}},"type":"object"}}},"description":"Audiencia encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Audiencia","tags":["Strategy"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateAudienceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Audiencia actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Audiencia","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios de la audiencia"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios de la audiencia","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/audiences/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en audiencia","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/StrategicInitiative"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Iniciativas"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Iniciativas","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateStrategicInitiativeRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Iniciativa creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Iniciativa","tags":["Strategy"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Iniciativa eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Iniciativa","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/StrategicInitiative"}},"type":"object"}}},"description":"Iniciativa encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Iniciativa","tags":["Strategy"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateStrategicInitiativeRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Iniciativa actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Iniciativa","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios de la iniciativa"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios de la iniciativa","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/initiatives/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en iniciativa","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Objective"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Objetivos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Objetivos","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateObjectiveRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Objetivo creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Objetivo","tags":["Strategy"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Objetivo eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Objetivo","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Objective"}},"type":"object"}}},"description":"Objetivo encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Objetivo","tags":["Strategy"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateObjectiveRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Objetivo actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Objetivo","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios del objetivo"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios del objetivo","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/objectives/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en objetivo","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/PainPoint"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Pain Points"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Pain Points","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreatePainPointRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pain Point creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Pain Point","tags":["Strategy"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pain Point eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Pain Point","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/PainPoint"}},"type":"object"}}},"description":"Pain Point encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Pain Point","tags":["Strategy"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdatePainPointRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pain Point actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Pain Point","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios del pain point"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios del pain point","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pain-points/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en pain point","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pillars

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"description":"ID de la estrategia. Opcional: sin ella se listan todos los pilares del cliente (incluidos los sin estrategia).","in":"query","name":"strategyId","required":false,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/StrategyPillar"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Pilares"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar pilares","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pillars

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateStrategyPillarRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pilar creado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear pilar (strategyId opcional: sin ella es un tema a nivel de cliente)","tags":["Strategy"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/strategy/pillars/{pillarId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"pillarId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pilar eliminado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar pilar","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"status","schema":{"enum":["draft","ready","active","on_hold","completed","archived"],"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/MarketingStrategy"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Estrategias"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar estrategias","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateMarketingStrategyRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Estrategia creada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear estrategia","tags":["Strategy"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/MarketingStrategy"}},"type":"object"}}},"description":"Estrategia"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener estrategia","tags":["Strategy"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateMarketingStrategyRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Estrategia actualizada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar estrategia","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies/{id}/activate

```json
{"description":"Requiere resumen, planteo del problema, enfoque, criterios de éxito y al menos un objetivo vinculado; si falta algo responde 400 y el mensaje indica qué.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Estrategia activada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Estrategia incompleta o sin objetivo vinculado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Activar estrategia","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies/{id}/archive

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Estrategia archivada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Archivar estrategia","tags":["Strategy"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/strategy/strategies/{id}/set-primary

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Estrategia marcada como principal"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Marcar estrategia como principal","tags":["Strategy"]}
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

## #/components/schemas/Audience

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"name":{"type":"string"},"portfolioItemId":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/ClientJourneyFramework

```json
{"properties":{"enabled":{"description":"false cuando el funnel está desactivado para el cliente","type":"boolean"},"framework":{"allOf":[{"$ref":"#/components/schemas/JourneyFramework"}],"nullable":true},"ref":{"description":"Ausente = framework por defecto (TOFU/MOFU/BOFU)","nullable":true,"properties":{"id":{"type":"string"},"source":{"enum":["system","organization","none"],"type":"string"}},"type":"object"}},"type":"object"}
```

## #/components/schemas/Comment

```json
{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"isResolved":{"type":"boolean"},"parentId":{"nullable":true,"type":"string"},"recordId":{"type":"string"},"tableName":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/CreateAudienceRequest

```json
{"properties":{"description":{"type":"string"},"name":{"type":"string"},"portfolioItemId":{"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"}},"required":["name"],"type":"object"}
```

## #/components/schemas/CreateMarketingStrategyRequest

```json
{"properties":{"approach":{"type":"string"},"budgetEstimate":{"type":"number"},"isPrimary":{"type":"boolean"},"name":{"type":"string"},"ownerId":{"type":"string"},"periodEnd":{"type":"integer"},"periodStart":{"type":"integer"},"portfolioItemId":{"type":"string"},"positioning":{"type":"string"},"primaryChannel":{"type":"string"},"primaryOffer":{"type":"string"},"problemStatement":{"type":"string"},"rationale":{"type":"string"},"reviewCadence":{"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"secondaryChannels":{"items":{"type":"string"},"type":"array"},"strategyType":{"type":"string"},"successCriteria":{"type":"string"},"summary":{"type":"string"}},"required":["name"],"type":"object"}
```

## #/components/schemas/CreateObjectiveRequest

```json
{"properties":{"currentValue":{"type":"number"},"description":{"type":"string"},"endDate":{"type":"integer"},"initialValue":{"type":"number"},"intentType":{"enum":["strategic","acquisition","activation","retention","expansion","operational"],"type":"string"},"kpiName":{"type":"string"},"portfolioItemId":{"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"startDate":{"type":"integer"},"status":{"type":"string"},"targetValue":{"type":"number"},"title":{"type":"string"},"type":{"type":"string"}},"required":["title","type"],"type":"object"}
```

## #/components/schemas/CreatePainPointRequest

```json
{"properties":{"category":{"type":"string"},"description":{"type":"string"},"group":{"type":"string"},"industry":{"type":"string"},"portfolioItemId":{"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"severity":{"enum":["low","medium","high","critical"],"type":"string"},"title":{"type":"string"}},"required":["title","severity"],"type":"object"}
```

## #/components/schemas/CreateStrategicInitiativeRequest

```json
{"properties":{"audienceIds":{"description":"Linked target audiences (ids).","items":{"type":"string"},"type":"array"},"initiativeType":{"enum":["content","growth","performance","ops"],"type":"string"},"kind":{"description":"What the initiative is; absent behaves as \"project\". A CONTENT campaign is kind \"campaign\" here; ad campaigns live in the Ads module.","enum":["always_on","campaign","project","experiment"],"type":"string"},"name":{"type":"string"},"objectiveIds":{"description":"Linked objectives (ids).","items":{"type":"string"},"type":"array"},"parentInitiativeId":{"description":"Parent initiative for nesting (max 3 levels, no cycles).","type":"string"},"pillarId":{"type":"string"},"primaryChannel":{"type":"string"},"profileKey":{"description":"Kind of initiative profile: campaign or generic. See MCP tukigrowth_list_initiative_profiles.","type":"string"},"spec":{"additionalProperties":true,"description":"Structured values of the profile (concept, key message, channels, KPIs, milestones...). Validated against the profile; an invalid key returns the list of valid ones.","type":"object"},"strategyId":{"description":"Optional: omit it to create a strategy-less initiative or content campaign.","type":"string"},"successCriteria":{"type":"string"},"summary":{"type":"string"},"targetPhases":{"description":"Journey phases this initiative targets; stage-level targeting stays on the pieces.","items":{"enum":["awareness","consideration","conversion","retention","advocacy"],"type":"string"},"type":"array"}},"required":["name"],"type":"object"}
```

## #/components/schemas/CreateStrategyPillarRequest

```json
{"properties":{"description":{"type":"string"},"name":{"type":"string"},"strategyId":{"description":"Opcional: sin ella se crea un pilar a nivel de cliente (sin estrategia).","type":"string"}},"required":["name"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/JourneyFramework

```json
{"properties":{"description":{"type":"string"},"id":{"type":"string"},"label":{"type":"string"},"stages":{"items":{"$ref":"#/components/schemas/JourneyStage"},"type":"array"}},"type":"object"}
```

## #/components/schemas/JourneyStage

```json
{"properties":{"description":{"type":"string"},"id":{"description":"Identificador de la etapa (letras, números, guion y guion bajo)","type":"string"},"label":{"type":"string"},"phase":{"description":"Fase normalizada de la etapa","enum":["awareness","consideration","conversion","retention","advocacy"],"type":"string"}},"required":["id","label","phase"],"type":"object"}
```

## #/components/schemas/MarketingStrategy

```json
{"properties":{"_id":{"type":"string"},"approach":{"nullable":true,"type":"string"},"budgetEstimate":{"nullable":true,"type":"number"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"isPrimary":{"type":"boolean"},"name":{"type":"string"},"ownerId":{"nullable":true,"type":"string"},"periodEnd":{"nullable":true,"type":"integer"},"periodStart":{"nullable":true,"type":"integer"},"portfolioItemId":{"nullable":true,"type":"string"},"positioning":{"nullable":true,"type":"string"},"primaryChannel":{"nullable":true,"type":"string"},"primaryOffer":{"nullable":true,"type":"string"},"problemStatement":{"nullable":true,"type":"string"},"rationale":{"nullable":true,"type":"string"},"reviewCadence":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"nullable":true,"type":"string"},"secondaryChannels":{"items":{"type":"string"},"nullable":true,"type":"array"},"status":{"enum":["draft","ready","active","on_hold","completed","archived"],"type":"string"},"strategyType":{"nullable":true,"type":"string"},"successCriteria":{"nullable":true,"type":"string"},"summary":{"nullable":true,"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/Objective

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"currentValue":{"type":"number"},"description":{"nullable":true,"type":"string"},"endDate":{"nullable":true,"type":"integer"},"initialValue":{"nullable":true,"type":"number"},"intentType":{"enum":["strategic","acquisition","activation","retention","expansion","operational"],"nullable":true,"type":"string"},"kpiName":{"nullable":true,"type":"string"},"portfolioItemId":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"nullable":true,"type":"string"},"startDate":{"nullable":true,"type":"integer"},"status":{"type":"string"},"targetValue":{"nullable":true,"type":"number"},"title":{"type":"string"},"type":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/PainPoint

```json
{"properties":{"_id":{"type":"string"},"aiGenerated":{"nullable":true,"type":"boolean"},"category":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"group":{"nullable":true,"type":"string"},"industry":{"nullable":true,"type":"string"},"portfolioItemId":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"nullable":true,"type":"string"},"severity":{"enum":["low","medium","high","critical"],"type":"string"},"status":{"enum":["draft","active","archived"],"nullable":true,"type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/SetClientJourneyFrameworkRequest

```json
{"properties":{"id":{"description":"Requerido salvo que source sea none","type":"string"},"mapping":{"additionalProperties":{"nullable":true,"type":"string"},"description":"Mueve registros existentes de una etapa anterior a una etapa del nuevo framework (null limpia la etapa)","type":"object"},"source":{"enum":["system","organization","none"],"type":"string"}},"required":["source"],"type":"object"}
```

## #/components/schemas/StrategicInitiative

```json
{"properties":{"_id":{"type":"string"},"audienceIds":{"description":"Linked target audiences (ids).","items":{"type":"string"},"type":"array"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"initiativeType":{"enum":["content","growth","performance","ops"],"type":"string"},"kind":{"description":"What the initiative is; absent behaves as \"project\". kind \"campaign\" is a CONTENT campaign (this entity). An ad campaign is a different object in the Ads module, linked through an initiative's `initiativeId`.","enum":["always_on","campaign","project","experiment"],"nullable":true,"type":"string"},"name":{"type":"string"},"objectiveIds":{"description":"Linked objectives (ids).","items":{"type":"string"},"type":"array"},"ownerId":{"nullable":true,"type":"string"},"parentInitiativeId":{"description":"Parent initiative for nesting (max 3 levels, no cycles).","nullable":true,"type":"string"},"periodEnd":{"nullable":true,"type":"integer"},"periodStart":{"nullable":true,"type":"integer"},"pillar":{"nullable":true,"type":"object"},"pillarId":{"nullable":true,"type":"string"},"primaryChannel":{"nullable":true,"type":"string"},"profileKey":{"description":"Kind of initiative profile: campaign or generic. See MCP tukigrowth_list_initiative_profiles.","nullable":true,"type":"string"},"spec":{"additionalProperties":true,"description":"Structured values of the profile (concept, key message, channels, KPIs, milestones...). Validated against the profile; an invalid key returns the list of valid ones.","nullable":true,"type":"object"},"status":{"enum":["draft","active","paused","completed","archived"],"type":"string"},"strategy":{"nullable":true,"type":"object"},"strategyId":{"nullable":true,"type":"string"},"successCriteria":{"nullable":true,"type":"string"},"summary":{"nullable":true,"type":"string"},"targetPhases":{"description":"Journey phases this initiative targets; stage-level targeting stays on the pieces.","items":{"enum":["awareness","consideration","conversion","retention","advocacy"],"type":"string"},"type":"array"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/StrategyPillar

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"name":{"type":"string"},"order":{"type":"integer"},"strategyId":{"description":"Estrategia a la que pertenece el pilar; null si es un tema a nivel de cliente.","nullable":true,"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateAudienceRequest

```json
{"properties":{"description":{"type":"string"},"name":{"type":"string"},"portfolioItemId":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateMarketingStrategyRequest

```json
{"properties":{"approach":{"type":"string"},"budgetEstimate":{"type":"number"},"isPrimary":{"type":"boolean"},"name":{"type":"string"},"ownerId":{"type":"string"},"periodEnd":{"type":"integer"},"periodStart":{"type":"integer"},"portfolioItemId":{"nullable":true,"type":"string"},"positioning":{"type":"string"},"primaryChannel":{"type":"string"},"primaryOffer":{"type":"string"},"problemStatement":{"type":"string"},"rationale":{"type":"string"},"reviewCadence":{"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"secondaryChannels":{"items":{"type":"string"},"type":"array"},"strategyType":{"type":"string"},"successCriteria":{"type":"string"},"summary":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateObjectiveRequest

```json
{"properties":{"currentValue":{"type":"number"},"description":{"type":"string"},"endDate":{"type":"integer"},"initialValue":{"type":"number"},"intentType":{"enum":["strategic","acquisition","activation","retention","expansion","operational"],"type":"string"},"kpiName":{"type":"string"},"portfolioItemId":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"startDate":{"type":"integer"},"status":{"type":"string"},"targetValue":{"type":"number"},"title":{"type":"string"},"type":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdatePainPointRequest

```json
{"properties":{"category":{"type":"string"},"description":{"type":"string"},"group":{"type":"string"},"industry":{"type":"string"},"portfolioItemId":{"nullable":true,"type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"severity":{"enum":["low","medium","high","critical"],"type":"string"},"title":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateStrategicInitiativeRequest

```json
{"properties":{"audienceIds":{"description":"Send null to clear.","items":{"type":"string"},"nullable":true,"type":"array"},"initiativeType":{"enum":["content","growth","performance","ops"],"type":"string"},"kind":{"description":"Send null to clear (absent behaves as \"project\").","enum":["always_on","campaign","project","experiment"],"nullable":true,"type":"string"},"name":{"type":"string"},"objectiveIds":{"description":"Send null to clear.","items":{"type":"string"},"nullable":true,"type":"array"},"parentInitiativeId":{"description":"Send null to clear the parent.","nullable":true,"type":"string"},"pillarId":{"type":"string"},"primaryChannel":{"type":"string"},"profileKey":{"description":"Send null to clear.","nullable":true,"type":"string"},"spec":{"additionalProperties":true,"description":"Structured values of the profile. Replaces the whole spec, so send all the values to keep. Send null to clear.","nullable":true,"type":"object"},"status":{"enum":["draft","active","paused","completed","archived"],"type":"string"},"strategyId":{"description":"Send null to make the initiative strategy-less.","nullable":true,"type":"string"},"successCriteria":{"type":"string"},"summary":{"type":"string"},"targetPhases":{"description":"Send null to clear.","items":{"enum":["awareness","consideration","conversion","retention","advocacy"],"type":"string"},"nullable":true,"type":"array"}},"type":"object"}
```
