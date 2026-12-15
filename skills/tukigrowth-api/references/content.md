<!-- Generated from OpenAPI by scripts/api_reference.py -->
# content

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/assets

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ContentAsset"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Assets"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Assets","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/assets

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateAssetRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Asset creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Asset","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/confirm

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/AssetConfirmRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/AssetConfirmResponse"}},"type":"object"}}},"description":"Asset confirmado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Confirmar carga de asset","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/presign

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/AssetPresignRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/AssetPresignResponse"}},"type":"object"}}},"description":"URL de carga generada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Generar URL de carga para asset","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/upload

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"multipart/form-data":{"schema":{"properties":{"description":{"type":"string"},"file":{"format":"binary","type":"string"},"folder":{"type":"string"},"name":{"type":"string"},"tags":{"type":"string"}},"required":["file"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/AssetConfirmResponse"}},"type":"object"}}},"description":"Asset subido"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Subir un asset","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/upload/bulk

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"multipart/form-data":{"schema":{"properties":{"files":{"items":{"format":"binary","type":"string"},"type":"array"},"folder":{"type":"string"}},"required":["files"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/AssetConfirmResponse"}}},"description":"Assets subidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Subir múltiples assets","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Asset eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Asset","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ContentAsset"}},"type":"object"}}},"description":"Asset encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Asset","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/assets/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateAssetRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Asset actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Asset","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/brief-profiles

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/BriefProfile"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Perfiles de brief"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar perfiles de brief y sus campos estructurados (spec)","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/brief-templates

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BriefTemplates"}},"type":"object"}}},"description":"Templates de brief"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar templates de brief disponibles (sistema, organización y cliente)","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ContentBrief"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Briefs"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Briefs","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateContentBriefRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brief creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Brief","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brief eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Brief","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ContentBrief"}},"type":"object"}}},"description":"Brief encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Brief","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateContentBriefRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brief actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Brief","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios del brief"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios del brief","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en brief","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/briefs/{id}/submit

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brief enviado a revisión"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Enviar brief a revisión","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Ephemeris"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Efemérides"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Efemérides","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateEphemerisRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Efeméride creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Efeméride","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides/bulk

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/EphemeridesBulkRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción masiva ejecutada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Acciones masivas sobre efemérides","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides/by-month

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"month","required":true,"schema":{"type":"integer"}},{"in":"query","name":"year","schema":{"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Ephemeris"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Efemérides del mes"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar efemérides por mes","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides/upcoming

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"limit","schema":{"type":"integer"}},{"in":"query","name":"daysAhead","schema":{"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Ephemeris"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Próximas efemérides"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar próximas efemérides","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Efeméride eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Efeméride","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Ephemeris"}},"type":"object"}}},"description":"Efeméride encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Efeméride","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/ephemerides/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateEphemerisRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Efeméride actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Efeméride","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/reference

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ReferenceContent"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Reference Content"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Reference Content","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/reference

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateReferenceContentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reference Conten creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Reference Conten","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/categories

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ReferenceCategory"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Reference Categories"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Reference Categories","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/categories

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateReferenceCategoryRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reference Categorie creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Reference Categorie","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/categories/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/RemoveReferenceCategoryRequest"}}},"required":false},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Categoria eliminada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar categoria de referencia","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/categories/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ReferenceCategory"}},"type":"object"}}},"description":"Reference Categorie encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Reference Categorie","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/categories/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateReferenceCategoryRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reference Categorie actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Reference Categorie","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reference Conten eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Reference Conten","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ReferenceContent"}},"type":"object"}}},"description":"Reference Conten encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Reference Conten","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/reference/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateReferenceContentRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Reference Conten actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Reference Conten","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/PlanningRrss"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Posts RRSS"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Posts RRSS","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateRrssRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Posts RRS creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Posts RRS","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Posts RRS eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Posts RRS","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/PlanningRrss"}},"type":"object"}}},"description":"Posts RRS encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Posts RRS","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateRrssRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Posts RRS actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Posts RRS","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios del post RRSS"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios del post RRSS","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/rrss/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en post RRSS","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/website

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/PlanningWebsite"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Contenidos Web"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Contenidos Web","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/website

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateWebsiteRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contenidos We creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Contenidos We","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/website/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contenidos We eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Contenidos We","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/website/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/PlanningWebsite"}},"type":"object"}}},"description":"Contenidos We encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Contenidos We","tags":["Content"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/content/website/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateWebsiteRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Contenidos We actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Contenidos We","tags":["Content"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/content/website/{id}/publish

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"example":{"data":{"id":"page_id","result":"unscheduled"}},"type":"object"}}},"description":"OK"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"La página no está programada (CMS_NOT_SCHEDULED)"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Cancelar la publicación programada de un contenido web","tags":["Content"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/content/website/{id}/publish

```json
{"description":"Qué falta para publicar la página en WordPress o EmDash: motivo de bloqueo (`blockedBy`, `scheduleBlockedBy`), fecha programada, último error, confirmación requerida, pasos y sitio destino.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"example":{"data":{"blockedBy":null,"needsConfirmation":null,"publishing":false,"scheduledAt":null,"status":"approved","steps":["update","publish"],"target":{"platform":"wordpress","siteUrl":"https://example.com"}}},"type":"object"}}},"description":"OK"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Estado de publicación de un contenido web","tags":["Content"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/content/website/{id}/publish

```json
{"description":"TukiGrowth crea o actualiza la entrada en el CMS conectado (WordPress o EmDash) y la publica. Con `publishAt` la página queda programada y TukiGrowth la publica en esa fecha. La publicación corre en segundo plano: consulta el resultado con GET.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"collection":{"description":"Colección de EmDash para una entrada nueva.","type":"string"},"confirmBodyConversion":{"description":"Confirma convertir el cuerpo de WordPress a HTML simple.","type":"boolean"},"confirmLiveUpdate":{"description":"Confirma que publicar actualiza la página publicada.","type":"boolean"},"platform":{"description":"CMS destino de una página no vinculada, si hay dos conectados.","enum":["wordpress","emdash"],"type":"string"},"publishAt":{"description":"Fecha de publicación programada; sin ella se publica ahora.","format":"date-time","type":"string"}},"type":"object"}}},"required":false},"responses":{"200":{"content":{"application/json":{"schema":{"example":{"data":{"id":"page_id","result":"publishing"}},"type":"object"}}},"description":"OK"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Bloqueado o datos inválidos (códigos CMS_*, CONFIRMATION_REQUIRED)"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Publicar ahora o programar un contenido web","tags":["Content"]}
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

## #/components/schemas/AssetConfirmRequest

```json
{"properties":{"description":{"type":"string"},"fileSize":{"type":"integer"},"folder":{"type":"string"},"key":{"type":"string"},"mimeType":{"type":"string"},"name":{"type":"string"},"tags":{"items":{"type":"string"},"type":"array"}},"required":["key"],"type":"object"}
```

## #/components/schemas/AssetConfirmResponse

```json
{"properties":{"fileSize":{"nullable":true,"type":"integer"},"id":{"type":"string"},"key":{"type":"string"},"type":{"type":"string"},"url":{"type":"string"}},"type":"object"}
```

## #/components/schemas/AssetPresignRequest

```json
{"properties":{"contentType":{"type":"string"},"filename":{"type":"string"},"folder":{"type":"string"}},"required":["filename","contentType"],"type":"object"}
```

## #/components/schemas/AssetPresignResponse

```json
{"properties":{"assetType":{"type":"string"},"key":{"type":"string"},"publicUrl":{"type":"string"},"uploadUrl":{"type":"string"}},"type":"object"}
```

## #/components/schemas/BriefProfile

```json
{"properties":{"appliesTo":{"items":{"enum":["brief","initiative"],"type":"string"},"type":"array"},"checklist":{"items":{"properties":{"key":{"type":"string"},"label":{"type":"string"}},"type":"object"},"type":"array"},"description":{"type":"string"},"fields":{"items":{"$ref":"#/components/schemas/BriefProfileField"},"type":"array"},"key":{"type":"string"},"label":{"type":"string"},"recommendedLinks":{"items":{"properties":{"benefit":{"type":"string"},"kind":{"type":"string"}},"type":"object"},"type":"array"}},"type":"object"}
```

## #/components/schemas/BriefProfileField

```json
{"properties":{"aiInstruction":{"nullable":true,"type":"string"},"entityKind":{"nullable":true,"type":"string"},"help":{"type":"string"},"key":{"type":"string"},"label":{"type":"string"},"options":{"items":{"properties":{"label":{"type":"string"},"value":{"type":"string"}},"type":"object"},"nullable":true,"type":"array"},"recommended":{"type":"boolean"},"type":{"enum":["text","text_list","markdown","select","multiselect","number","date","link","link_list","entity_ref"],"type":"string"}},"type":"object"}
```

## #/components/schemas/BriefTemplate

```json
{"properties":{"customFields":{"items":{"$ref":"#/components/schemas/BriefProfileField"},"nullable":true,"type":"array"},"defaults":{"nullable":true,"type":"object"},"description":{"nullable":true,"type":"string"},"fieldOverrides":{"additionalProperties":true,"nullable":true,"type":"object"},"name":{"type":"string"},"profileKey":{"type":"string"},"ref":{"description":"Use as `template` when creating a brief.","type":"string"},"skeleton":{"description":"Markdown skeleton for the brief body.","type":"string"},"source":{"enum":["system","organization","client"],"type":"string"}},"type":"object"}
```

## #/components/schemas/BriefTemplates

```json
{"properties":{"client":{"items":{"$ref":"#/components/schemas/BriefTemplate"},"type":"array"},"organization":{"items":{"$ref":"#/components/schemas/BriefTemplate"},"type":"array"},"system":{"items":{"$ref":"#/components/schemas/BriefTemplate"},"type":"array"}},"type":"object"}
```

## #/components/schemas/Comment

```json
{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"isResolved":{"type":"boolean"},"parentId":{"nullable":true,"type":"string"},"recordId":{"type":"string"},"tableName":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/ContentAsset

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"fileSize":{"nullable":true,"type":"integer"},"folder":{"nullable":true,"type":"string"},"name":{"type":"string"},"tags":{"items":{"type":"string"},"type":"array"},"type":{"enum":["image","video","doc","link","other"],"type":"string"},"url":{"type":"string"}},"type":"object"}
```

## #/components/schemas/ContentBrief

```json
{"properties":{"_id":{"type":"string"},"audienceIds":{"description":"Linked target audiences (ids).","items":{"type":"string"},"type":"array"},"clientId":{"type":"string"},"comments":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"formats":{"items":{"type":"string"},"type":"array"},"funnelLevel":{"deprecated":true,"description":"Legacy alias of journeyStageId. Only populated for TOFU, MOFU and BOFU.","type":"string"},"initiativeId":{"nullable":true,"type":"string"},"journeyPhase":{"description":"Normalized phase of the stage; set by the server.","enum":["awareness","consideration","conversion","retention","advocacy"],"readOnly":true,"type":"string"},"journeyStageId":{"description":"Stage id of the client's journey framework (for the default framework: TOFU, MOFU or BOFU). Send null on update to clear it.","type":"string"},"media":{"items":{"$ref":"#/components/schemas/MediaItem"},"nullable":true,"type":"array"},"objectiveId":{"nullable":true,"type":"string"},"painPointIds":{"description":"Linked pain points (ids).","items":{"type":"string"},"type":"array"},"parentBriefId":{"description":"Umbrella brief this brief belongs to (max 3 levels).","type":"string"},"period":{"nullable":true,"type":"string"},"portfolioItemId":{"description":"Offer unit the brief is about.","type":"string"},"priority":{"enum":["low","medium","high","critical"],"nullable":true,"type":"string"},"profileKey":{"description":"Kind of brief: generic, seo_article, social_post, email, ad_creative or campaign. See GET .../content/brief-profiles.","type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"spec":{"additionalProperties":true,"description":"Structured values of the profile (keywords, outline, sources, call to action...). Validated against the profile; an invalid key returns the list of valid ones. Put this content here, not in description.","type":"object"},"status":{"type":"string"},"strategyId":{"nullable":true,"type":"string"},"strategyPillarId":{"nullable":true,"type":"string"},"template":{"description":"Template reference: system:<key>, client:<id> or organization:<id>. See GET .../content/brief-templates.","type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/CreateAssetRequest

```json
{"properties":{"fileSize":{"type":"integer"},"folder":{"type":"string"},"name":{"type":"string"},"tags":{"items":{"type":"string"},"type":"array"},"type":{"enum":["image","video","doc","link","other"],"type":"string"},"url":{"type":"string"}},"required":["name","type","url"],"type":"object"}
```

## #/components/schemas/CreateContentBriefRequest

```json
{"properties":{"audienceIds":{"description":"Linked target audiences (ids).","items":{"type":"string"},"type":"array"},"comments":{"type":"string"},"description":{"type":"string"},"formats":{"items":{"type":"string"},"type":"array"},"funnelLevel":{"deprecated":true,"description":"Legacy alias of journeyStageId. Only populated for TOFU, MOFU and BOFU.","type":"string"},"initiativeId":{"type":"string"},"journeyPhase":{"description":"Normalized phase of the stage; set by the server.","enum":["awareness","consideration","conversion","retention","advocacy"],"readOnly":true,"type":"string"},"journeyStageId":{"description":"Stage id of the client's journey framework (for the default framework: TOFU, MOFU or BOFU). Send null on update to clear it.","type":"string"},"media":{"items":{"$ref":"#/components/schemas/MediaItem"},"type":"array"},"objectiveId":{"type":"string"},"painPointIds":{"description":"Linked pain points (ids).","items":{"type":"string"},"type":"array"},"parentBriefId":{"description":"Umbrella brief this brief belongs to (max 3 levels).","type":"string"},"period":{"type":"string"},"portfolioItemId":{"description":"Offer unit the brief is about.","type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"profileKey":{"description":"Kind of brief: generic, seo_article, social_post, email, ad_creative or campaign. See GET .../content/brief-profiles.","type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"spec":{"additionalProperties":true,"description":"Structured values of the profile (keywords, outline, sources, call to action...). Validated against the profile; an invalid key returns the list of valid ones. Put this content here, not in description.","type":"object"},"strategyId":{"type":"string"},"strategyPillarId":{"type":"string"},"template":{"description":"Template reference: system:<key>, client:<id> or organization:<id>. See GET .../content/brief-templates.","type":"string"},"title":{"type":"string"}},"required":["title"],"type":"object"}
```

## #/components/schemas/CreateEphemerisRequest

```json
{"properties":{"category":{"enum":["holiday","observance","event","promotion","other"],"type":"string"},"country":{"type":"string"},"day":{"type":"integer"},"description":{"type":"string"},"isRecurring":{"type":"boolean"},"month":{"type":"integer"},"region":{"type":"string"},"sourceUrl":{"type":"string"},"tags":{"items":{"type":"string"},"type":"array"},"title":{"type":"string"},"year":{"type":"integer"}},"required":["title","month","day","isRecurring","category"],"type":"object"}
```

## #/components/schemas/CreateReferenceCategoryRequest

```json
{"properties":{"color":{"type":"string"},"name":{"type":"string"}},"required":["name","color"],"type":"object"}
```

## #/components/schemas/CreateReferenceContentRequest

```json
{"properties":{"categoryId":{"type":"string"},"description":{"type":"string"},"mediaType":{"enum":["link","text","image","video","file"],"type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"proposedBy":{"type":"string"},"purpose":{"type":"string"},"status":{"enum":["idea","draft","review","approved","archived"],"type":"string"},"title":{"type":"string"},"url":{"type":"string"}},"required":["title","mediaType","priority"],"type":"object"}
```

## #/components/schemas/CreateRrssRequest

```json
{"properties":{"campaign":{"type":"string"},"channel":{"type":"string"},"contentType":{"type":"string"},"deadline":{"type":"integer"},"isPaid":{"type":"boolean"},"title":{"type":"string"}},"required":["title","channel","contentType"],"type":"object"}
```

## #/components/schemas/CreateWebsiteRequest

```json
{"properties":{"briefId":{"type":"string"},"category":{"type":"string"},"content":{"type":"string"},"contentType":{"enum":["article","landing","page","faq","other"],"type":"string"},"deadline":{"type":"integer"},"externalId":{"type":"string"},"externalPlatform":{"type":"string"},"featuredImage":{"$ref":"#/components/schemas/FeaturedImage"},"funnelLevel":{"deprecated":true,"description":"Legacy alias of journeyStageId. Only populated for TOFU, MOFU and BOFU.","type":"string"},"initiativeId":{"type":"string"},"isSynced":{"type":"boolean"},"journeyPhase":{"description":"Normalized phase of the stage; set by the server.","enum":["awareness","consideration","conversion","retention","advocacy"],"readOnly":true,"type":"string"},"journeyStageId":{"description":"Stage id of the client's journey framework (for the default framework: TOFU, MOFU or BOFU). Send null on update to clear it.","type":"string"},"media":{"items":{"$ref":"#/components/schemas/MediaItem"},"type":"array"},"priority":{"enum":["critical","high","medium","low"],"type":"string"},"publishAt":{"type":"integer"},"rawContent":{"type":"string"},"seoFocusKeyword":{"type":"string"},"seoKeywordsSecondary":{"items":{"type":"string"},"type":"array"},"seoMetaDescription":{"type":"string"},"seoMetaTitle":{"type":"string"},"seoScore":{"type":"integer"},"status":{"type":"string"},"strategyId":{"type":"string"},"syncPlatform":{"type":"string"},"title":{"type":"string"},"urlSlug":{"type":"string"}},"required":["title","contentType"],"type":"object"}
```

## #/components/schemas/EphemeridesBulkRequest

```json
{"properties":{"action":{"enum":["delete","update_status"],"type":"string"},"ids":{"items":{"type":"string"},"type":"array"},"status":{"enum":["active","archived"],"nullable":true,"type":"string"}},"required":["action","ids"],"type":"object"}
```

## #/components/schemas/Ephemeris

```json
{"properties":{"_id":{"type":"string"},"category":{"enum":["holiday","observance","event","promotion","other"],"type":"string"},"clientId":{"type":"string"},"country":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"date":{"type":"integer"},"day":{"type":"integer"},"description":{"nullable":true,"type":"string"},"isRecurring":{"type":"boolean"},"month":{"type":"integer"},"region":{"nullable":true,"type":"string"},"sourceUrl":{"nullable":true,"type":"string"},"status":{"enum":["active","archived"],"type":"string"},"tags":{"items":{"type":"string"},"type":"array"},"title":{"type":"string"},"updatedAt":{"type":"integer"},"year":{"nullable":true,"type":"integer"}},"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/FeaturedImage

```json
{"properties":{"alt":{"nullable":true,"type":"string"},"url":{"type":"string"}},"required":["url"],"type":"object"}
```

## #/components/schemas/MediaItem

```json
{"properties":{"caption":{"nullable":true,"type":"string"},"order":{"type":"integer"},"thumbnail":{"nullable":true,"type":"string"},"type":{"enum":["image","video"],"type":"string"},"url":{"type":"string"}},"required":["type","url","order"],"type":"object"}
```

## #/components/schemas/PlanningRrss

```json
{"properties":{"_id":{"type":"string"},"channel":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"deadline":{"nullable":true,"type":"integer"},"isPaid":{"type":"boolean"},"status":{"enum":["idea","draft","to_approve","approved","scheduled","published","discarded"],"type":"string"},"title":{"type":"string"}},"type":"object"}
```

## #/components/schemas/PlanningWebsite

```json
{"properties":{"_id":{"type":"string"},"briefId":{"nullable":true,"type":"string"},"category":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"content":{"nullable":true,"type":"string"},"contentType":{"enum":["article","landing","page","faq","other"],"type":"string"},"createdAt":{"type":"integer"},"deadline":{"nullable":true,"type":"integer"},"externalId":{"nullable":true,"type":"string"},"externalPlatform":{"nullable":true,"type":"string"},"featuredImage":{"$ref":"#/components/schemas/FeaturedImage","nullable":true},"funnelLevel":{"deprecated":true,"description":"Legacy alias of journeyStageId. Only populated for TOFU, MOFU and BOFU.","nullable":true,"type":"string"},"initiativeId":{"nullable":true,"type":"string"},"isSynced":{"nullable":true,"type":"boolean"},"journeyPhase":{"description":"Normalized phase of the stage; set by the server.","enum":["awareness","consideration","conversion","retention","advocacy"],"readOnly":true,"type":"string"},"journeyStageId":{"description":"Stage id of the client's journey framework (for the default framework: TOFU, MOFU or BOFU). Send null on update to clear it.","nullable":true,"type":"string"},"media":{"items":{"$ref":"#/components/schemas/MediaItem"},"nullable":true,"type":"array"},"organizationId":{"type":"string"},"priority":{"enum":["critical","high","medium","low"],"type":"string"},"publishAt":{"nullable":true,"type":"integer"},"rawContent":{"nullable":true,"type":"string"},"seoFocusKeyword":{"nullable":true,"type":"string"},"seoKeywordsSecondary":{"items":{"type":"string"},"type":"array"},"seoMetaDescription":{"nullable":true,"type":"string"},"seoMetaTitle":{"nullable":true,"type":"string"},"seoScore":{"nullable":true,"type":"integer"},"status":{"type":"string"},"strategyId":{"nullable":true,"type":"string"},"syncPlatform":{"nullable":true,"type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"},"urlSlug":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/ReferenceCategory

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"color":{"type":"string"},"name":{"type":"string"},"order":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/ReferenceContent

```json
{"properties":{"_id":{"type":"string"},"categoryId":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"mediaType":{"enum":["link","text","image","video","file"],"type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"proposedBy":{"nullable":true,"type":"string"},"purpose":{"nullable":true,"type":"string"},"status":{"enum":["idea","draft","review","approved","archived"],"type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"},"url":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/RemoveReferenceCategoryRequest

```json
{"properties":{"targetCategoryId":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateAssetRequest

```json
{"properties":{"folder":{"type":"string"},"name":{"type":"string"},"tags":{"items":{"type":"string"},"type":"array"}},"type":"object"}
```

## #/components/schemas/UpdateContentBriefRequest

```json
{"properties":{"audienceIds":{"description":"Linked target audiences (ids).","items":{"type":"string"},"type":"array"},"comments":{"type":"string"},"description":{"type":"string"},"formats":{"items":{"type":"string"},"type":"array"},"funnelLevel":{"deprecated":true,"description":"Legacy alias of journeyStageId. Only populated for TOFU, MOFU and BOFU.","type":"string"},"initiativeId":{"type":"string"},"journeyPhase":{"description":"Normalized phase of the stage; set by the server.","enum":["awareness","consideration","conversion","retention","advocacy"],"readOnly":true,"type":"string"},"journeyStageId":{"description":"Stage id of the client's journey framework (for the default framework: TOFU, MOFU or BOFU). Send null on update to clear it.","type":"string"},"media":{"items":{"$ref":"#/components/schemas/MediaItem"},"type":"array"},"objectiveId":{"type":"string"},"painPointIds":{"description":"Linked pain points (ids).","items":{"type":"string"},"type":"array"},"parentBriefId":{"description":"Umbrella brief this brief belongs to (max 3 levels).","type":"string"},"period":{"type":"string"},"portfolioItemId":{"description":"Offer unit the brief is about.","type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"profileKey":{"description":"Kind of brief: generic, seo_article, social_post, email, ad_creative or campaign. See GET .../content/brief-profiles.","type":"string"},"scopeType":{"enum":["brand","portfolio_item"],"type":"string"},"spec":{"additionalProperties":true,"description":"Structured values of the profile (keywords, outline, sources, call to action...). Validated against the profile; an invalid key returns the list of valid ones. Put this content here, not in description.","type":"object"},"status":{"type":"string"},"strategyId":{"type":"string"},"strategyPillarId":{"type":"string"},"template":{"description":"Template reference: system:<key>, client:<id> or organization:<id>. Send null to detach the template without deleting the brief's values. See GET .../content/brief-templates.","nullable":true,"type":"string"},"title":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateEphemerisRequest

```json
{"properties":{"category":{"enum":["holiday","observance","event","promotion","other"],"type":"string"},"country":{"type":"string"},"day":{"type":"integer"},"description":{"type":"string"},"isRecurring":{"type":"boolean"},"month":{"type":"integer"},"region":{"type":"string"},"sourceUrl":{"type":"string"},"status":{"enum":["active","archived"],"type":"string"},"tags":{"items":{"type":"string"},"type":"array"},"title":{"type":"string"},"year":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateReferenceCategoryRequest

```json
{"properties":{"color":{"type":"string"},"name":{"type":"string"},"order":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateReferenceContentRequest

```json
{"properties":{"categoryId":{"type":"string"},"description":{"type":"string"},"mediaType":{"enum":["link","text","image","video","file"],"type":"string"},"priority":{"enum":["low","medium","high","critical"],"type":"string"},"proposedBy":{"type":"string"},"purpose":{"type":"string"},"status":{"enum":["idea","draft","review","approved","archived"],"type":"string"},"title":{"type":"string"},"url":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateRrssRequest

```json
{"properties":{"channel":{"type":"string"},"deadline":{"type":"integer"},"isPaid":{"type":"boolean"},"status":{"type":"string"},"title":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateWebsiteRequest

```json
{"properties":{"briefId":{"type":"string"},"category":{"type":"string"},"content":{"type":"string"},"contentType":{"enum":["article","landing","page","faq","other"],"type":"string"},"deadline":{"type":"integer"},"externalId":{"type":"string"},"externalPlatform":{"type":"string"},"featuredImage":{"$ref":"#/components/schemas/FeaturedImage"},"funnelLevel":{"deprecated":true,"description":"Legacy alias of journeyStageId. Only populated for TOFU, MOFU and BOFU.","type":"string"},"initiativeId":{"type":"string"},"isSynced":{"type":"boolean"},"journeyPhase":{"description":"Normalized phase of the stage; set by the server.","enum":["awareness","consideration","conversion","retention","advocacy"],"readOnly":true,"type":"string"},"journeyStageId":{"description":"Stage id of the client's journey framework (for the default framework: TOFU, MOFU or BOFU). Send null on update to clear it.","type":"string"},"media":{"items":{"$ref":"#/components/schemas/MediaItem"},"type":"array"},"priority":{"enum":["critical","high","medium","low"],"type":"string"},"publishAt":{"type":"integer"},"rawContent":{"type":"string"},"seoFocusKeyword":{"type":"string"},"seoKeywordsSecondary":{"items":{"type":"string"},"type":"array"},"seoMetaDescription":{"type":"string"},"seoMetaTitle":{"type":"string"},"seoScore":{"type":"integer"},"status":{"type":"string"},"strategyId":{"type":"string"},"syncPlatform":{"type":"string"},"title":{"type":"string"},"urlSlug":{"type":"string"}},"type":"object"}
```
