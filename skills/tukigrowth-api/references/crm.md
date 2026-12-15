<!-- Generated from OpenAPI by scripts/api_reference.py -->
# crm

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/custom-fields

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"description":"true lista los archivados","in":"query","name":"archived","schema":{"default":false,"type":"boolean"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/LeadCustomField"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Campos personalizados"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar campos personalizados de leads (organización y cliente)","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/custom-fields

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateLeadCustomFieldRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Campo creado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"},"409":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"La clave ya existe"}},"summary":"Crear campo personalizado del cliente","tags":["CRM"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/crm/custom-fields/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Campo archivado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Archivar campo personalizado (los leads conservan sus valores)","tags":["CRM"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/crm/custom-fields/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateLeadCustomFieldRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Campo actualizado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Cambio de tipo incompatible o datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar campo personalizado del cliente","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/custom-fields/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Restaurado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar campo personalizado archivado","tags":["CRM"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/forms

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"description":"true lista los archivados","in":"query","name":"archived","schema":{"default":false,"type":"boolean"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/LeadForm"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Formularios con captureUrl y campos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar formularios de captura","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/forms

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateLeadFormRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Formulario creado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos o campo inexistente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear formulario de captura","tags":["CRM"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/crm/forms/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Formulario archivado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Archivar formulario (deja de aceptar envíos)","tags":["CRM"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/forms/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/LeadForm"}},"type":"object"}}},"description":"Formulario"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener formulario con URL de captura y ejemplo","tags":["CRM"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/crm/forms/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateLeadFormRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Formulario actualizado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos o campo inexistente"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar formulario","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/forms/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Restaurado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar formulario archivado","tags":["CRM"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/lead-sources

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/LeadSource"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Fuentes de Leads"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Fuentes de Leads","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/lead-sources

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateLeadSourceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Fuentes de Lead creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Fuentes de Lead","tags":["CRM"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/crm/lead-sources/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/RemoveLeadSourceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Fuente eliminada y leads reasignados"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar fuente de leads con reasignación","tags":["CRM"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/lead-sources/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/LeadSource"}},"type":"object"}}},"description":"Fuentes de Lead encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Fuentes de Lead","tags":["CRM"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/crm/lead-sources/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateLeadSourceRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Fuentes de Lead actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Fuentes de Lead","tags":["CRM"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Lead"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Leads"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Leads","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateLeadRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Lead creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Lead","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads/bulk

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/LeadsBulkRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción masiva ejecutada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Acciones masivas sobre leads","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads/capture

```json
{"description":"Endpoint público para recibir envíos de formularios configurados. Requiere API Key con permisos de escritura sobre el cliente.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/LeadCaptureRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/LeadCaptureResponse"}}},"description":"Lead capturado"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"},"422":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Campos personalizados inválidos o requeridos faltantes (INVALID_FIELDS; details.errors lista clave y código)"},"429":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Too many submissions"},"500":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Error interno"}},"summary":"Capturar lead desde formulario externo","tags":["CRM"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Lead eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Lead","tags":["CRM"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Lead"}},"type":"object"}}},"description":"Lead encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Lead","tags":["CRM"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateLeadRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Lead actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Lead","tags":["CRM"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/crm/leads/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Lead restaurado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar lead eliminado","tags":["CRM"]}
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

## #/components/schemas/CreateLeadCustomFieldRequest

```json
{"properties":{"key":{"description":"Opcional: minúsculas, dígitos y _; empieza con letra. Por defecto se arma desde label","type":"string"},"label":{"type":"string"},"options":{"description":"Requerido para select y multi_select","items":{"$ref":"#/components/schemas/LeadCustomFieldOption"},"type":"array"},"requiredByDefault":{"type":"boolean"},"type":{"enum":["text","long_text","number","date","select","multi_select","boolean","email","phone","url"],"type":"string"}},"required":["label","type"],"type":"object"}
```

## #/components/schemas/CreateLeadFormRequest

```json
{"properties":{"allowedOrigins":{"items":{"type":"string"},"type":"array"},"autoEnrich":{"type":"boolean"},"consentText":{"type":"string"},"defaultAssigneeId":{"type":"string"},"defaultLeadScore":{"type":"number"},"defaultStatusKey":{"type":"string"},"description":{"type":"string"},"fields":{"description":"Claves de /crm/custom-fields","items":{"$ref":"#/components/schemas/LeadFormField"},"type":"array"},"honeypotFieldName":{"type":"string"},"isActive":{"type":"boolean"},"name":{"type":"string"},"requireConsent":{"type":"boolean"},"slug":{"type":"string"},"sourceId":{"type":"string"}},"required":["name","slug"],"type":"object"}
```

## #/components/schemas/CreateLeadRequest

```json
{"properties":{"assignedTo":{"type":"string"},"companyName":{"type":"string"},"customFields":{"additionalProperties":true,"description":"Solo claves definidas en /crm/custom-fields; cada valor se convierte al tipo del campo. null o \"\" borra la clave. Valores inválidos: 422 INVALID_FIELDS","type":"object"},"email":{"format":"email","type":"string"},"firstName":{"type":"string"},"lastName":{"type":"string"},"leadScore":{"maximum":100,"minimum":0,"type":"integer"},"notes":{"type":"string"},"sourceId":{"type":"string"},"statusKey":{"type":"string"}},"required":["email"],"type":"object"}
```

## #/components/schemas/CreateLeadSourceRequest

```json
{"properties":{"color":{"example":"#16A34A","type":"string"},"name":{"type":"string"}},"required":["name","color"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Lead

```json
{"properties":{"_id":{"type":"string"},"assignedTo":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"companyName":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"customFields":{"additionalProperties":true,"description":"Valores de campos personalizados por clave (ver /crm/custom-fields)","type":"object"},"email":{"format":"email","type":"string"},"firstName":{"nullable":true,"type":"string"},"isDeleted":{"type":"boolean"},"lastName":{"nullable":true,"type":"string"},"leadScore":{"maximum":100,"minimum":0,"type":"integer"},"sourceId":{"nullable":true,"type":"string"},"statusKey":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/LeadCaptureRequest

```json
{"properties":{"formSlug":{"description":"Slug del formulario de captura","type":"string"},"metadata":{"additionalProperties":true,"description":"Datos de contexto como utm_source, pageUrl, etc.","type":"object"},"submission":{"properties":{"campaign":{"type":"string"},"companyName":{"type":"string"},"consent":{"type":"boolean"},"customFields":{"additionalProperties":true,"description":"Valores por clave. Los campos definidos se validan (y los requeridos por el formulario son obligatorios); las claves sin definición se guardan tal cual y se informan en unknownFields","type":"object"},"email":{"format":"email","type":"string"},"firstName":{"type":"string"},"lastName":{"type":"string"},"notes":{"type":"string"},"phone":{"type":"string"}},"required":["email"],"type":"object"}},"required":["formSlug"],"type":"object"}
```

## #/components/schemas/LeadCaptureResponse

```json
{"properties":{"data":{"properties":{"interactionId":{"type":"string"},"isNew":{"type":"boolean"},"leadId":{"type":"string"},"ok":{"type":"boolean"},"unknownFields":{"description":"Claves de customFields sin definición (se guardaron sin validar)","items":{"type":"string"},"type":"array"}},"type":"object"}},"type":"object"}
```

## #/components/schemas/LeadCustomField

```json
{"properties":{"_id":{"type":"string"},"createdAt":{"type":"integer"},"isDeleted":{"type":"boolean"},"key":{"description":"Clave usada en customFields; no cambia","type":"string"},"label":{"type":"string"},"options":{"items":{"$ref":"#/components/schemas/LeadCustomFieldOption"},"type":"array"},"order":{"type":"number"},"requiredByDefault":{"type":"boolean"},"scope":{"description":"Los de la organización se ven pero solo se editan desde la organización","enum":["organization","client"],"type":"string"},"type":{"enum":["text","long_text","number","date","select","multi_select","boolean","email","phone","url"],"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/LeadCustomFieldOption

```json
{"properties":{"label":{"type":"string"},"value":{"type":"string"}},"required":["value","label"],"type":"object"}
```

## #/components/schemas/LeadForm

```json
{"properties":{"_id":{"type":"string"},"allowedOrigins":{"items":{"type":"string"},"type":"array"},"autoEnrich":{"type":"boolean"},"captureExample":{"description":"Solo en GET por id","properties":{"curl":{"type":"string"},"javascript":{"type":"string"}},"type":"object"},"captureUrl":{"description":"POST con X-API-Key y JSON { formSlug, email, ..., customFields }","type":"string"},"clientId":{"type":"string"},"consentText":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"defaultAssigneeId":{"nullable":true,"type":"string"},"defaultLeadScore":{"type":"number"},"defaultStatusKey":{"nullable":true,"type":"string"},"description":{"nullable":true,"type":"string"},"fields":{"description":"Campos personalizados que acepta, en orden","items":{"properties":{"key":{"type":"string"},"label":{"type":"string"},"options":{"items":{"$ref":"#/components/schemas/LeadCustomFieldOption"},"type":"array"},"required":{"type":"boolean"},"type":{"type":"string"}},"type":"object"},"type":"array"},"honeypotFieldName":{"nullable":true,"type":"string"},"isActive":{"type":"boolean"},"isDeleted":{"type":"boolean"},"name":{"type":"string"},"requireConsent":{"type":"boolean"},"slug":{"description":"Se envía como formSlug a la URL de captura","type":"string"},"sourceId":{"nullable":true,"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/LeadFormField

```json
{"properties":{"key":{"type":"string"},"required":{"type":"boolean"}},"required":["key","required"],"type":"object"}
```

## #/components/schemas/LeadSource

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"color":{"type":"string"},"createdAt":{"type":"integer"},"name":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/LeadsBulkRequest

```json
{"properties":{"action":{"enum":["remove","restore","update_status","assign"],"type":"string"},"assignedTo":{"nullable":true,"type":"string"},"ids":{"items":{"type":"string"},"type":"array"},"statusKey":{"nullable":true,"type":"string"}},"required":["action","ids"],"type":"object"}
```

## #/components/schemas/RemoveLeadSourceRequest

```json
{"properties":{"targetSourceId":{"type":"string"}},"required":["targetSourceId"],"type":"object"}
```

## #/components/schemas/UpdateLeadCustomFieldRequest

```json
{"properties":{"label":{"type":"string"},"options":{"items":{"$ref":"#/components/schemas/LeadCustomFieldOption"},"type":"array"},"order":{"type":"number"},"requiredByDefault":{"type":"boolean"},"type":{"description":"Solo a un tipo compatible con los valores guardados","enum":["text","long_text","number","date","select","multi_select","boolean","email","phone","url"],"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateLeadFormRequest

```json
{"properties":{"allowedOrigins":{"items":{"type":"string"},"type":"array"},"autoEnrich":{"type":"boolean"},"consentText":{"nullable":true,"type":"string"},"defaultAssigneeId":{"nullable":true,"type":"string"},"defaultLeadScore":{"type":"number"},"defaultStatusKey":{"nullable":true,"type":"string"},"description":{"nullable":true,"type":"string"},"fields":{"description":"Reemplaza la lista completa","items":{"$ref":"#/components/schemas/LeadFormField"},"type":"array"},"honeypotFieldName":{"nullable":true,"type":"string"},"isActive":{"type":"boolean"},"name":{"type":"string"},"requireConsent":{"type":"boolean"},"slug":{"type":"string"},"sourceId":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateLeadRequest

```json
{"properties":{"assignedTo":{"type":"string"},"companyName":{"type":"string"},"customFields":{"additionalProperties":true,"description":"Solo claves definidas en /crm/custom-fields; cada valor se convierte al tipo del campo. null o \"\" borra la clave. Valores inválidos: 422 INVALID_FIELDS","type":"object"},"email":{"format":"email","type":"string"},"firstName":{"type":"string"},"lastName":{"type":"string"},"leadScore":{"maximum":100,"minimum":0,"type":"integer"},"notes":{"type":"string"},"sourceId":{"type":"string"},"statusKey":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateLeadSourceRequest

```json
{"properties":{"color":{"type":"string"},"name":{"type":"string"}},"type":"object"}
```
