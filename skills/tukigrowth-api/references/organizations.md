<!-- Generated from OpenAPI by scripts/api_reference.py -->
# organizations

## GET /api/v1/organizations

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Organization"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de organizaciones"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"}},"summary":"Listar organizaciones del usuario","tags":["Organizations"]}
```

## POST /api/v1/organizations

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateOrganizationRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Organización creada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida"},"409":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Slug ya en uso"}},"summary":"Crear organización","tags":["Organizations"]}
```

## GET /api/v1/organizations/{orgId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Organization"}},"type":"object"}}},"description":"Organización"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener organización","tags":["Organizations"]}
```

## PATCH /api/v1/organizations/{orgId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateOrganizationRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Organización actualizada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar organización","tags":["Organizations"]}
```

## GET /api/v1/organizations/{orgId}/activity

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ActivityLog"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Actividad de la organización"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar actividad de la organización","tags":["Organizations"]}
```

## GET /api/v1/organizations/{orgId}/comments/mentions

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"query","name":"clientId","schema":{"type":"string"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}},{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"description":"Profile id of the mentioned user (admin/owner scope)","in":"query","name":"mentionedUserId","schema":{"type":"string"}},{"description":"Profile id of the user who mentioned","in":"query","name":"mentionedBy","schema":{"type":"string"}},{"description":"Epoch ms (inclusive)","in":"query","name":"fromDate","schema":{"type":"integer"}},{"description":"Epoch ms (inclusive)","in":"query","name":"toDate","schema":{"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"createdAt":{"type":"integer"},"mentionedBy":{"description":"Same as triggeredByUserId","type":"string"},"mentionedUserId":{"description":"Same as recipientId","type":"string"},"readAt":{"type":"integer"},"recordId":{"type":"string"},"tableName":{"type":"string"},"title":{"type":"string"},"triggeredByName":{"type":"string"},"triggeredByUserId":{"type":"string"},"type":{"enum":["mention"],"type":"string"}},"type":"object"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Menciones en comentarios de la organización"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Buscar menciones en comentarios de la organización","tags":["Organizations"]}
```

## GET /api/v1/organizations/{orgId}/journey-frameworks

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/OrganizationJourneyFrameworks"}},"type":"object"}}},"description":"Frameworks de journey"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar frameworks de journey (catálogo del sistema y propios)","tags":["Organizations"]}
```

## POST /api/v1/organizations/{orgId}/journey-frameworks

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateJourneyFrameworkRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Framework creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear un framework de journey de la organización","tags":["Organizations"]}
```

## DELETE /api/v1/organizations/{orgId}/journey-frameworks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Framework eliminado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar un framework de journey de la organización (falla si algún cliente lo usa)","tags":["Organizations"]}
```

## PATCH /api/v1/organizations/{orgId}/journey-frameworks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateJourneyFrameworkRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Framework actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar un framework de journey de la organización","tags":["Organizations"]}
```

## GET /api/v1/organizations/{orgId}/members

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Member"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de miembros"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar miembros","tags":["Organizations"]}
```

## POST /api/v1/organizations/{orgId}/members

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/InviteMemberRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Miembro invitado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Usuario no registrado"}},"summary":"Invitar miembro","tags":["Organizations"]}
```

## DELETE /api/v1/organizations/{orgId}/members/{userId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/userId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Miembro eliminado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar miembro de la organización","tags":["Organizations"]}
```

## PATCH /api/v1/organizations/{orgId}/members/{userId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/userId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateRoleRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Rol actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Cambiar rol de miembro","tags":["Organizations"]}
```

## GET /api/v1/organizations/{orgId}/projects

```json
{"description":"Grupos de tareas para trabajo que no es un cliente de la plataforma. Rechazado para API keys limitadas a un cliente.","parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"query","name":"includeArchived","schema":{"type":"boolean"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/PlanningProject"},"type":"array"}},"type":"object"}}},"description":"Planning projects, sorted by name"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List planning projects","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreatePlanningProjectRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Project created"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data or duplicate name"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create planning project (owners and admins)","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/projects/{projectId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/PlanningProject"}},"type":"object"}}},"description":"Planning project"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Get planning project","tags":["Projects"],"x-module":"tasks"}
```

## PATCH /api/v1/organizations/{orgId}/projects/{projectId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdatePlanningProjectRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Project updated"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Update planning project (owners and admins; archived projects are read-only)","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/archive

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Project archived"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Archive planning project (its tasks and hours stay as read-only history)","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Project restored"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"An active project already has its name"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restore archived planning project","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/projects/{projectId}/tasks

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"in":"query","name":"status","schema":{"type":"string"}},{"in":"query","name":"priority","schema":{"enum":["low","medium","high","critical"],"type":"string"}},{"in":"query","name":"assigneeId","schema":{"type":"string"}},{"in":"query","name":"categoryId","schema":{"type":"string"}},{"description":"Open tasks whose due day ended (overdue from 00:00 of the next day in the organization timezone)","in":"query","name":"overdue","schema":{"type":"boolean"}},{"in":"query","name":"dueBefore","schema":{"type":"integer"}},{"in":"query","name":"dueAfter","schema":{"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Task"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Project tasks"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List tasks of a planning project","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/tasks

```json
{"description":"Categorías de /task-categories; responsables de la organización; no admite recursos de contenido.","parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task created"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create task in a planning project","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/tasks/bulk/assign

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/BulkTaskAssignRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"example":{"updated":0},"type":"object"}}},"description":"OK"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Bulk assign project tasks","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/tasks/bulk/status

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/BulkTaskStatusRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"example":{"updated":0},"type":"object"}}},"description":"OK"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Bulk update project task status","tags":["Projects"],"x-module":"tasks"}
```

## DELETE /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task deleted"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Delete project task","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Task"}},"type":"object"}}},"description":"Task"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Get project task","tags":["Projects"],"x-module":"tasks"}
```

## PATCH /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task updated"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Update project task","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}/activity

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"},{"in":"query","name":"limit","schema":{"default":50,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ActivityLog"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Task activity"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List project task activity","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Task comments"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List project task comments","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comment created"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create project task comment","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/projects/{projectId}/tasks/{id}/move

```json
{"description":"Mueve la tarea con sus subtareas, horas, checklist, comentarios y adjuntos. Una subtarea solo se mueve con su padre.","parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"path","name":"projectId","required":true,"schema":{"type":"string"}},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/MoveTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/MoveTaskResponse"}}},"description":"Task moved"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid target or move blocked"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Move a project task to a client or another project","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/task-categories

```json
{"description":"Compartidas por todos los clientes y por los proyectos; las tareas de proyecto solo aceptan estas como categoryId.","parameters":[{"$ref":"#/components/parameters/orgId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/TaskCategory"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Organization task categories"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List the organization's task categories","tags":["Projects"],"x-module":"tasks"}
```

## GET /api/v1/organizations/{orgId}/tasks

```json
{"description":"Cada tarea tiene clientId o projectId. Solo incluye clientes con el módulo de tareas activo; los proyectos archivados quedan afuera salvo includeArchivedProjects.","parameters":[{"$ref":"#/components/parameters/orgId"},{"in":"query","name":"status","schema":{"type":"string"}},{"in":"query","name":"priority","schema":{"enum":["low","medium","high","critical"],"type":"string"}},{"in":"query","name":"assigneeId","schema":{"type":"string"}},{"in":"query","name":"clientId","schema":{"type":"string"}},{"in":"query","name":"projectId","schema":{"type":"string"}},{"description":"Solo tareas de proyectos","in":"query","name":"onlyProjects","schema":{"type":"boolean"}},{"in":"query","name":"includeArchivedProjects","schema":{"type":"boolean"}},{"in":"query","name":"categoryId","schema":{"type":"string"}},{"description":"Open tasks whose due day ended (overdue from 00:00 of the next day in the organization timezone)","in":"query","name":"overdue","schema":{"type":"boolean"}},{"in":"query","name":"dueBefore","schema":{"type":"integer"}},{"in":"query","name":"dueAfter","schema":{"type":"integer"}},{"in":"query","name":"limit","schema":{"default":25,"type":"integer"}},{"in":"query","name":"cursor","schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"hasMore":{"type":"boolean"},"items":{"items":{"$ref":"#/components/schemas/Task"},"type":"array"},"nextCursor":{"nullable":true,"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Cross-client task list, only including clients where the tasks module is enabled"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"List tasks across every client and planning project in the organization","tags":["Projects"],"x-module":"tasks"}
```

## POST /api/v1/organizations/{orgId}/tasks

```json
{"description":"Exactamente uno de clientId o projectId (400 si no); un cliente o proyecto de otra organización responde 404.","parameters":[{"$ref":"#/components/parameters/orgId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateOrganizationTaskRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Task created"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Invalid data or not exactly one of clientId and projectId"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Create task for a client or a planning project","tags":["Projects"],"x-module":"tasks"}
```

## #/components/parameters/orgId

```json
{"description":"ID de la organización","in":"path","name":"orgId","required":true,"schema":{"type":"string"}}
```

## #/components/parameters/resourceId

```json
{"description":"ID del recurso","in":"path","name":"id","required":true,"schema":{"type":"string"}}
```

## #/components/parameters/userId

```json
{"description":"ID del usuario","in":"path","name":"userId","required":true,"schema":{"type":"string"}}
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

## #/components/schemas/CreateJourneyFrameworkRequest

```json
{"properties":{"basedOn":{"description":"Id del framework del sistema usado como base","type":"string"},"description":{"type":"string"},"name":{"type":"string"},"stages":{"items":{"$ref":"#/components/schemas/JourneyStage"},"maxItems":10,"minItems":2,"type":"array"}},"required":["name","stages"],"type":"object"}
```

## #/components/schemas/CreateOrganizationRequest

```json
{"properties":{"name":{"type":"string"},"slug":{"type":"string"}},"required":["name","slug"],"type":"object"}
```

## #/components/schemas/CreateOrganizationTaskRequest

```json
{"allOf":[{"$ref":"#/components/schemas/CreateTaskRequest"},{"description":"Exactamente uno de clientId o projectId","properties":{"clientId":{"type":"string"},"projectId":{"type":"string"}},"type":"object"}]}
```

## #/components/schemas/CreatePlanningProjectRequest

```json
{"properties":{"counterpartName":{"type":"string"},"description":{"type":"string"},"name":{"description":"Único entre los proyectos activos","type":"string"}},"required":["name"],"type":"object"}
```

## #/components/schemas/CreateTaskRequest

```json
{"properties":{"assetIds":{"items":{"type":"string"},"type":"array"},"assigneeId":{"type":"string"},"categoryId":{"type":"string"},"description":{"type":"string"},"dueDate":{"type":"integer"},"externalRefs":{"items":{"properties":{"externalId":{"type":"string"},"platform":{"enum":["trello","youtrack","jira","asana","other"],"type":"string"},"url":{"type":"string"}},"type":"object"},"type":"array"},"plannedEndAt":{"type":"integer"},"plannedStartAt":{"type":"integer"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"requestedAt":{"type":"integer"},"startedAt":{"type":"integer"},"status":{"type":"string"},"title":{"type":"string"}},"required":["title"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/InviteMemberRequest

```json
{"properties":{"email":{"format":"email","type":"string"},"role":{"enum":["admin","editor","approver","commenter","viewer"],"type":"string"}},"required":["email","role"],"type":"object"}
```

## #/components/schemas/JourneyFramework

```json
{"properties":{"description":{"type":"string"},"id":{"type":"string"},"label":{"type":"string"},"stages":{"items":{"$ref":"#/components/schemas/JourneyStage"},"type":"array"}},"type":"object"}
```

## #/components/schemas/JourneyStage

```json
{"properties":{"description":{"type":"string"},"id":{"description":"Identificador de la etapa (letras, números, guion y guion bajo)","type":"string"},"label":{"type":"string"},"phase":{"description":"Fase normalizada de la etapa","enum":["awareness","consideration","conversion","retention","advocacy"],"type":"string"}},"required":["id","label","phase"],"type":"object"}
```

## #/components/schemas/Member

```json
{"properties":{"_id":{"type":"string"},"isActive":{"type":"boolean"},"role":{"enum":["admin","editor","approver","commenter","viewer"],"type":"string"},"user":{"properties":{"email":{"type":"string"},"fullName":{"nullable":true,"type":"string"}},"type":"object"},"userId":{"type":"string"}},"type":"object"}
```

## #/components/schemas/MoveTaskRequest

```json
{"description":"Exactamente uno de clientId o projectId, de la misma organización","properties":{"clientId":{"type":"string"},"projectId":{"type":"string"}},"type":"object"}
```

## #/components/schemas/MoveTaskResponse

```json
{"properties":{"data":{"properties":{"cleared":{"description":"Lo que el destino no tiene y se reemplazó o borró","items":{"enum":["status","category","assignee"],"type":"string"},"type":"array"},"id":{"type":"string"},"movedSubtasks":{"type":"integer"}},"type":"object"}},"type":"object"}
```

## #/components/schemas/Organization

```json
{"properties":{"_id":{"type":"string"},"createdAt":{"type":"integer"},"membershipRole":{"enum":["owner","admin","editor","approver","commenter","viewer"],"type":"string"},"name":{"type":"string"},"slug":{"type":"string"},"status":{"enum":["active","paused","archived"],"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/OrganizationJourneyFrameworks

```json
{"properties":{"custom":{"items":{"properties":{"_id":{"type":"string"},"basedOn":{"nullable":true,"type":"string"},"clientCount":{"type":"integer"},"description":{"nullable":true,"type":"string"},"name":{"type":"string"},"stages":{"items":{"$ref":"#/components/schemas/JourneyStage"},"type":"array"},"updatedAt":{"type":"integer"}},"type":"object"},"type":"array"},"system":{"items":{"$ref":"#/components/schemas/JourneyFramework"},"type":"array"}},"type":"object"}
```

## #/components/schemas/PlanningProject

```json
{"properties":{"_id":{"type":"string"},"counterpartName":{"description":"Para quién es el trabajo; vacío si es interno","nullable":true,"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"name":{"type":"string"},"organizationId":{"type":"string"},"status":{"enum":["active","archived"],"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/Task

```json
{"properties":{"_id":{"type":"string"},"assetIds":{"items":{"type":"string"},"type":"array"},"assigneeId":{"nullable":true,"type":"string"},"categoryId":{"nullable":true,"type":"string"},"clientId":{"description":"Cliente de la tarea; vacío si pertenece a un proyecto","nullable":true,"type":"string"},"completedAt":{"nullable":true,"type":"integer"},"createdAt":{"type":"integer"},"createdBy":{"nullable":true,"type":"string"},"description":{"nullable":true,"type":"string"},"dueDate":{"nullable":true,"type":"integer"},"externalRefs":{"items":{"properties":{"externalId":{"type":"string"},"lastSyncedAt":{"nullable":true,"type":"integer"},"platform":{"enum":["trello","youtrack","jira","asana","other"],"type":"string"},"url":{"nullable":true,"type":"string"}},"type":"object"},"type":"array"},"organizationId":{"type":"string"},"plannedEndAt":{"nullable":true,"type":"integer"},"plannedStartAt":{"nullable":true,"type":"integer"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"projectId":{"description":"Proyecto de planificación de la tarea; vacío si pertenece a un cliente","nullable":true,"type":"string"},"requestedAt":{"nullable":true,"type":"integer"},"startedAt":{"nullable":true,"type":"integer"},"status":{"type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"},"updatedBy":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/TaskCategory

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"color":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"name":{"type":"string"},"order":{"type":"integer"},"organizationId":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateJourneyFrameworkRequest

```json
{"properties":{"description":{"type":"string"},"mapping":{"additionalProperties":{"nullable":true,"type":"string"},"description":"Optional decisions for removed stages, applied in batches to clients using this framework. Map to a remaining/new stage, use null to clear, or omit a source stage to preserve its stored stage and phase.","type":"object"},"name":{"type":"string"},"stages":{"items":{"$ref":"#/components/schemas/JourneyStage"},"maxItems":10,"minItems":2,"type":"array"}},"type":"object"}
```

## #/components/schemas/UpdateOrganizationRequest

```json
{"properties":{"name":{"type":"string"},"status":{"enum":["active","paused","archived"],"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdatePlanningProjectRequest

```json
{"properties":{"counterpartName":{"description":"Vacío borra","type":"string"},"description":{"description":"Vacío borra","type":"string"},"name":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateRoleRequest

```json
{"properties":{"role":{"enum":["admin","editor","approver","commenter","viewer"],"type":"string"}},"required":["role"],"type":"object"}
```

## #/components/schemas/UpdateTaskRequest

```json
{"properties":{"assetIds":{"items":{"type":"string"},"type":"array"},"assigneeId":{"type":"string"},"categoryId":{"type":"string"},"completedAt":{"type":"integer"},"description":{"type":"string"},"dueDate":{"type":"integer"},"externalRefs":{"items":{"properties":{"externalId":{"type":"string"},"lastSyncedAt":{"type":"integer"},"platform":{"enum":["trello","youtrack","jira","asana","other"],"type":"string"},"url":{"type":"string"}},"type":"object"},"type":"array"},"plannedEndAt":{"type":"integer"},"plannedStartAt":{"type":"integer"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"requestedAt":{"type":"integer"},"startedAt":{"type":"integer"},"title":{"type":"string"}},"type":"object"}
```
