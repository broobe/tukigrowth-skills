<!-- Generated from OpenAPI by scripts/api_reference.py -->
# services

## GET /api/v1/organizations/{orgId}/clients/{clientId}/services/packages

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ServicePackage"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Paquetes"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Paquetes","tags":["Services"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/services/packages

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreatePackageRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Paquete creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Paquete","tags":["Services"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/services/packages/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Paquete eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Paquete","tags":["Services"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/services/packages/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ServicePackage"}},"type":"object"}}},"description":"Paquete encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Paquete","tags":["Services"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/services/packages/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdatePackageRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Paquete actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Paquete","tags":["Services"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/services/projects

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ServiceProject"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Proyectos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Proyectos","tags":["Services"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/services/projects

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateProjectRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Proyecto creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Proyecto","tags":["Services"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/services/projects/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Proyecto eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Proyecto","tags":["Services"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/services/projects/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ServiceProject"}},"type":"object"}}},"description":"Proyecto encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Proyecto","tags":["Services"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/services/projects/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateProjectRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Proyecto actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Proyecto","tags":["Services"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/services/services

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Service"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Servicios"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Servicios","tags":["Services"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/services/services

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateServiceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Servicio creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Servicio","tags":["Services"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/services/services/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Servicio eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Servicio","tags":["Services"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/services/services/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Service"}},"type":"object"}}},"description":"Servicio encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Servicio","tags":["Services"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/services/services/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateServiceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Servicio actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Servicio","tags":["Services"]}
```

## #/components/schemas/CreatePackageRequest

```json
{"properties":{"currency":{"type":"string"},"description":{"type":"string"},"monthlyFee":{"type":"number"},"name":{"type":"string"},"serviceIds":{"items":{"type":"string"},"type":"array"}},"required":["name","monthlyFee","serviceIds"],"type":"object"}
```

## #/components/schemas/CreateProjectRequest

```json
{"properties":{"endDate":{"type":"integer"},"name":{"type":"string"},"notes":{"type":"string"},"servicePackageId":{"type":"string"},"startDate":{"type":"integer"},"status":{"enum":["active","paused","completed","cancelled"],"type":"string"}},"required":["name","status"],"type":"object"}
```

## #/components/schemas/CreateServiceRequest

```json
{"properties":{"billingType":{"enum":["one_off","retainer","hourly"],"type":"string"},"category":{"type":"string"},"description":{"type":"string"},"name":{"type":"string"},"priceFrom":{"type":"number"}},"required":["name","priceFrom","billingType"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Service

```json
{"properties":{"_id":{"type":"string"},"billingType":{"enum":["one_off","retainer","hourly"],"type":"string"},"category":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"name":{"type":"string"},"priceFrom":{"type":"number"}},"type":"object"}
```

## #/components/schemas/ServicePackage

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"currency":{"type":"string"},"description":{"nullable":true,"type":"string"},"monthlyFee":{"type":"number"},"name":{"type":"string"},"serviceIds":{"items":{"type":"string"},"type":"array"},"servicesIncluded":{"items":{"type":"string"},"type":"array"}},"type":"object"}
```

## #/components/schemas/ServiceProject

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"endDate":{"nullable":true,"type":"integer"},"name":{"type":"string"},"notes":{"nullable":true,"type":"string"},"servicePackageId":{"nullable":true,"type":"string"},"startDate":{"nullable":true,"type":"integer"},"status":{"enum":["active","paused","completed","cancelled"],"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdatePackageRequest

```json
{"properties":{"currency":{"type":"string"},"description":{"type":"string"},"monthlyFee":{"type":"number"},"name":{"type":"string"},"serviceIds":{"items":{"type":"string"},"type":"array"}},"type":"object"}
```

## #/components/schemas/UpdateProjectRequest

```json
{"properties":{"endDate":{"type":"integer"},"name":{"type":"string"},"notes":{"type":"string"},"servicePackageId":{"type":"string"},"startDate":{"type":"integer"},"status":{"enum":["active","paused","completed","cancelled"],"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateServiceRequest

```json
{"properties":{"billingType":{"enum":["one_off","retainer","hourly"],"type":"string"},"category":{"type":"string"},"description":{"type":"string"},"name":{"type":"string"},"priceFrom":{"type":"number"}},"type":"object"}
```
