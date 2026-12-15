<!-- Generated from OpenAPI by scripts/api_reference.py -->
# tasks

## GET /api/v1/organizations/{orgId}/clients/{clientId}/tasks

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"status","schema":{"type":"string"}},{"in":"query","name":"priority","schema":{"enum":["low","medium","high","critical"],"type":"string"}},{"in":"query","name":"assigneeId","schema":{"type":"string"}},{"in":"query","name":"categoryId","schema":{"type":"string"}},{"description":"Open tasks whose due day ended (overdue from 00:00 of the next day in the organization timezone)","in":"query","name":"overdue","schema":{"type":"boolean"}},{"in":"query","name":"dueBefore","schema":{"type":"integer"}},{"in":"query","name":"dueAfter","schema":{"type":"integer"}},{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Task"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"List of tasks"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List tasks","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/tasks

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task created"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create task","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/tasks/bulk/assign

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/BulkTaskAssignRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"example":{"updated":0},"type":"object"}}},"description":"OK"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Bulk assign tasks","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/tasks/bulk/status

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/BulkTaskStatusRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"example":{"updated":0},"type":"object"}}},"description":"OK"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Bulk update task status","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/tasks/categories

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/TaskCategory"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Task categories"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List task categories","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/tasks/categories

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateTaskCategoryRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Category created"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create task category","tags":["Projects"],"x-module":"tasks"}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/tasks/categories/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/RemoveTaskCategoryRequest"}}},"required":false},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Category deleted"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Delete task category","tags":["Projects"],"x-module":"tasks"}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/tasks/categories/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateTaskCategoryRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Category updated"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Update task category","tags":["Projects"],"x-module":"tasks"}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task deleted"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Delete task","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Task"}},"type":"object"}}},"description":"Task"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Get task","tags":["Projects"],"x-module":"tasks"}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task updated"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Update task","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}/activity

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"},{"in":"query","name":"limit","schema":{"default":50,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ActivityLog"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Task activity"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List task activity","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Task comments"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List task comments","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comment created"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create task comment","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/tasks/{id}/move

```json
{"description":"Mueve la tarea con sus subtareas, horas y checklist. Una tarea con recursos de contenido no puede salir de su cliente; una con comentarios o adjuntos no puede ir a un proyecto (TASK_OWNER_CHANGE_BLOCKED); una subtarea solo se mueve con su padre.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/MoveTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/MoveTaskResponse"}}},"description":"Task moved"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid target or move blocked"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Move a client task to another client or a planning project","tags":["Projects"],"x-module":"tasks"}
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

## #/components/schemas/BulkTaskAssignRequest

```json
{"properties":{"assigneeId":{"nullable":true,"type":"string"},"ids":{"items":{"type":"string"},"type":"array"}},"required":["ids"],"type":"object"}
```

## #/components/schemas/BulkTaskStatusRequest

```json
{"properties":{"ids":{"items":{"type":"string"},"type":"array"},"status":{"type":"string"}},"required":["ids","status"],"type":"object"}
```

## #/components/schemas/Comment

```json
{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"isResolved":{"type":"boolean"},"parentId":{"nullable":true,"type":"string"},"recordId":{"type":"string"},"tableName":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/CreateTaskCategoryRequest

```json
{"properties":{"color":{"type":"string"},"name":{"type":"string"},"order":{"type":"integer"}},"required":["name"],"type":"object"}
```

## #/components/schemas/CreateTaskRequest

```json
{"properties":{"assetIds":{"items":{"type":"string"},"type":"array"},"assigneeId":{"type":"string"},"categoryId":{"type":"string"},"description":{"type":"string"},"dueDate":{"type":"integer"},"externalRefs":{"items":{"properties":{"externalId":{"type":"string"},"platform":{"enum":["trello","youtrack","jira","asana","other"],"type":"string"},"url":{"type":"string"}},"type":"object"},"type":"array"},"plannedEndAt":{"type":"integer"},"plannedStartAt":{"type":"integer"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"requestedAt":{"type":"integer"},"startedAt":{"type":"integer"},"status":{"type":"string"},"title":{"type":"string"}},"required":["title"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/MoveTaskRequest

```json
{"description":"Exactamente uno de clientId o projectId, de la misma organización","properties":{"clientId":{"type":"string"},"projectId":{"type":"string"}},"type":"object"}
```

## #/components/schemas/MoveTaskResponse

```json
{"properties":{"data":{"properties":{"cleared":{"description":"Lo que el destino no tiene y se reemplazó o borró","items":{"enum":["status","category","assignee"],"type":"string"},"type":"array"},"id":{"type":"string"},"movedSubtasks":{"type":"integer"}},"type":"object"}},"type":"object"}
```

## #/components/schemas/RemoveTaskCategoryRequest

```json
{"properties":{"reassignToId":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/Task

```json
{"properties":{"_id":{"type":"string"},"assetIds":{"items":{"type":"string"},"type":"array"},"assigneeId":{"nullable":true,"type":"string"},"categoryId":{"nullable":true,"type":"string"},"clientId":{"description":"Cliente de la tarea; vacío si pertenece a un proyecto","nullable":true,"type":"string"},"completedAt":{"nullable":true,"type":"integer"},"createdAt":{"type":"integer"},"createdBy":{"nullable":true,"type":"string"},"description":{"nullable":true,"type":"string"},"dueDate":{"nullable":true,"type":"integer"},"externalRefs":{"items":{"properties":{"externalId":{"type":"string"},"lastSyncedAt":{"nullable":true,"type":"integer"},"platform":{"enum":["trello","youtrack","jira","asana","other"],"type":"string"},"url":{"nullable":true,"type":"string"}},"type":"object"},"type":"array"},"organizationId":{"type":"string"},"plannedEndAt":{"nullable":true,"type":"integer"},"plannedStartAt":{"nullable":true,"type":"integer"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"projectId":{"description":"Proyecto de planificación de la tarea; vacío si pertenece a un cliente","nullable":true,"type":"string"},"requestedAt":{"nullable":true,"type":"integer"},"startedAt":{"nullable":true,"type":"integer"},"status":{"type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"},"updatedBy":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/TaskCategory

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"color":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"name":{"type":"string"},"order":{"type":"integer"},"organizationId":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateTaskCategoryRequest

```json
{"properties":{"color":{"type":"string"},"name":{"type":"string"},"order":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateTaskRequest

```json
{"properties":{"assetIds":{"items":{"type":"string"},"type":"array"},"assigneeId":{"type":"string"},"categoryId":{"type":"string"},"completedAt":{"type":"integer"},"description":{"type":"string"},"dueDate":{"type":"integer"},"externalRefs":{"items":{"properties":{"externalId":{"type":"string"},"lastSyncedAt":{"type":"integer"},"platform":{"enum":["trello","youtrack","jira","asana","other"],"type":"string"},"url":{"type":"string"}},"type":"object"},"type":"array"},"plannedEndAt":{"type":"integer"},"plannedStartAt":{"type":"integer"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"requestedAt":{"type":"integer"},"startedAt":{"type":"integer"},"title":{"type":"string"}},"type":"object"}
```
