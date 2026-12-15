<!-- Generated from OpenAPI by scripts/api_reference.py -->
# business-context

## GET /api/v1/organizations/{orgId}/clients/{clientId}/brand-manual

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BrandManual"}},"type":"object"}}},"description":"Manual de marca"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener el manual de marca (colores, tipografías y archivos)","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/brand-manual/files/{fileId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"fileId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/octet-stream":{"schema":{"format":"binary","type":"string"}}},"description":"Contenido del archivo. PNG, JPEG, WebP y PDF se entregan inline; SVG y otros tipos como application/octet-stream con Content-Disposition attachment."},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Descargar un archivo del manual de marca (binario; los SVG se entregan como descarga)","tags":["Clients"]}
```

## PUT /api/v1/organizations/{orgId}/clients/{clientId}/brand-manual/fonts

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/SaveBrandFontsRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BrandManualSaved"}},"type":"object"}}},"description":"Tipografías guardadas"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"},"409":{"description":"BRAND_MANUAL_CONFLICT: expectedUpdatedAt está desactualizado"}},"summary":"Reemplazar las tipografías del manual de marca","tags":["Clients"]}
```

## PUT /api/v1/organizations/{orgId}/clients/{clientId}/brand-manual/palette

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/SaveBrandPaletteRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BrandManualSaved"}},"type":"object"}}},"description":"Paleta guardada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"},"409":{"description":"BRAND_MANUAL_CONFLICT: expectedUpdatedAt está desactualizado"}},"summary":"Reemplazar la paleta de colores del manual de marca","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BrandProfile"}},"type":"object"}}},"description":"Brand Profile"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Brand Profile","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateBrandProfileRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brand Profile actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear o actualizar Brand Profile","tags":["Clients"]}
```

## PUT /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateBrandProfileRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brand Profile actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear o actualizar Brand Profile","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile/versions

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"limit","schema":{"default":50,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/BrandProfileVersion"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Versiones del Brand Profile"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar versiones del Brand Profile","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile/versions/{snapshotId}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"snapshotId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BrandProfileVersionDetail"}},"type":"object"}}},"description":"Versión del Brand Profile"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener versión del Brand Profile","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile/versions/{snapshotId}/compare

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"snapshotId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BrandProfileDiff"}},"type":"object"}}},"description":"Diferencias del Brand Profile"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Comparar versión del Brand Profile con la versión actual","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/brand-profile/versions/{snapshotId}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"snapshotId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Brand Profile restaurado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar versión del Brand Profile","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/business-context

```json
{"deprecated":true,"description":"Legacy alias of `/brand-profile`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BusinessContext"}},"type":"object"}}},"description":"Business context"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener business context (legacy)","tags":["Clients"]}
```

## PUT /api/v1/organizations/{orgId}/clients/{clientId}/business-context

```json
{"deprecated":true,"description":"Legacy alias of `/brand-profile`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateBusinessContextRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Business context actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear o actualizar business context (legacy)","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/business-profile

```json
{"deprecated":true,"description":"Legacy alias of `/brand-profile`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BusinessContext"}},"type":"object"}}},"description":"Business profile"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener business profile","tags":["Clients"]}
```

## PUT /api/v1/organizations/{orgId}/clients/{clientId}/business-profile

```json
{"deprecated":true,"description":"Legacy alias of `/brand-profile`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateBusinessContextRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Business profile actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear o actualizar business profile","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/offer-units

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"status","schema":{"enum":["active","archived"],"type":"string"}},{"in":"query","name":"unitType","schema":{"enum":["product","sub_product","module","plugin","add_on","service","sub_service"],"type":"string"}},{"in":"query","name":"parentUnitId","schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/OfferUnit"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Offer Units"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Offer Units del cliente","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/offer-units

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateOfferUnitRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Offer Unit creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Offer Unit","tags":["Clients"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/offer-units/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"id","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Offer Unit archivado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Archivar Offer Unit","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/offer-units/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"id","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/OfferUnit"}},"type":"object"}}},"description":"Offer Unit"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Offer Unit","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/offer-units/{id}

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"id","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateOfferUnitRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Offer Unit actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Offer Unit","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/portfolio-items

```json
{"deprecated":true,"description":"Legacy alias of `/offer-units`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"query","name":"status","schema":{"enum":["active","archived"],"type":"string"}},{"in":"query","name":"unitType","schema":{"enum":["product","sub_product","module","plugin","add_on","service","sub_service"],"type":"string"}},{"in":"query","name":"parentUnitId","schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/OfferUnit"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Portfolio items"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar ítems de portafolio del cliente","tags":["Clients"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/portfolio-items

```json
{"deprecated":true,"description":"Legacy alias of `/offer-units`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateOfferUnitRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Ítem de portafolio creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear ítem de portafolio","tags":["Clients"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/portfolio-items/{id}

```json
{"deprecated":true,"description":"Legacy alias of `/offer-units/{id}`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"id","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Ítem de portafolio archivado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Archivar ítem de portafolio","tags":["Clients"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/portfolio-items/{id}

```json
{"deprecated":true,"description":"Legacy alias of `/offer-units/{id}`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"id","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/OfferUnit"}},"type":"object"}}},"description":"Portfolio item"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener ítem de portafolio","tags":["Clients"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/portfolio-items/{id}

```json
{"deprecated":true,"description":"Legacy alias of `/offer-units/{id}`. Prefer the canonical path.","parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"id","required":true,"schema":{"type":"string"}}],"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateOfferUnitRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Ítem de portafolio actualizado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar ítem de portafolio","tags":["Clients"]}
```

## #/components/parameters/clientId

```json
{"description":"ID del cliente","in":"path","name":"clientId","required":true,"schema":{"type":"string"}}
```

## #/components/parameters/orgId

```json
{"description":"ID de la organización","in":"path","name":"orgId","required":true,"schema":{"type":"string"}}
```

## #/components/schemas/BrandColor

```json
{"properties":{"hex":{"example":"#1A2B3C","type":"string"},"id":{"description":"Optional; generated when omitted","type":"string"},"name":{"type":"string"},"role":{"enum":["primary","secondary","tertiary"],"type":"string"},"usage":{"type":"string"}},"required":["hex","role"],"type":"object"}
```

## #/components/schemas/BrandFont

```json
{"properties":{"family":{"type":"string"},"role":{"enum":["primary","secondary"],"type":"string"},"usage":{"type":"string"},"weights":{"items":{"type":"integer"},"type":"array"}},"required":["role","family"],"type":"object"}
```

## #/components/schemas/BrandManual

```json
{"properties":{"canEdit":{"type":"boolean"},"clientId":{"type":"string"},"colors":{"items":{"$ref":"#/components/schemas/BrandColor"},"type":"array"},"documents":{"items":{"$ref":"#/components/schemas/BrandManualFile"},"type":"array"},"fonts":{"items":{"$ref":"#/components/schemas/BrandFont"},"type":"array"},"logos":{"items":{"$ref":"#/components/schemas/BrandManualFile"},"type":"array"},"references":{"items":{"$ref":"#/components/schemas/BrandManualFile"},"type":"array"},"updatedAt":{"description":"Send back as expectedUpdatedAt when saving","type":"number"}},"type":"object"}
```

## #/components/schemas/BrandManualFile

```json
{"properties":{"contentType":{"type":"string"},"createdAt":{"type":"number"},"downloadPath":{"description":"Authenticated download route; send the same credentials as the API","type":"string"},"height":{"type":"number"},"id":{"type":"string"},"isPrimary":{"type":"boolean"},"name":{"type":"string"},"size":{"type":"number"},"width":{"type":"number"}},"type":"object"}
```

## #/components/schemas/BrandManualSaved

```json
{"properties":{"updatedAt":{"type":"number"}},"type":"object"}
```

## #/components/schemas/BrandProfile

```json
{"allOf":[{"$ref":"#/components/schemas/BusinessContext"}]}
```

## #/components/schemas/BrandProfileDiff

```json
{"properties":{"author":{"properties":{"email":{"type":"string"},"fullName":{"nullable":true,"type":"string"}},"type":"object"},"changes":{"items":{"properties":{"field":{"type":"string"},"next":{},"previous":{}},"type":"object"},"type":"array"},"createdAt":{"type":"integer"},"version":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/BrandProfileVersion

```json
{"properties":{"_id":{"type":"string"},"author":{"properties":{"email":{"type":"string"},"fullName":{"nullable":true,"type":"string"}},"type":"object"},"changeSummary":{"items":{"type":"string"},"type":"array"},"createdAt":{"type":"integer"},"createdBy":{"type":"string"},"restoredFromAt":{"nullable":true,"type":"integer"},"version":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/BrandProfileVersionDetail

```json
{"properties":{"_id":{"type":"string"},"author":{"properties":{"email":{"type":"string"},"fullName":{"nullable":true,"type":"string"}},"type":"object"},"changeSummary":{"items":{"type":"string"},"type":"array"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"createdBy":{"type":"string"},"restoredFromAt":{"nullable":true,"type":"integer"},"snapshot":{"type":"object"},"sourceContextId":{"type":"string"},"version":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/BusinessContext

```json
{"properties":{"_id":{"type":"string"},"aliases":{"items":{"type":"string"},"type":"array"},"audienceType":{"nullable":true,"type":"string"},"brandKeywords":{"items":{"type":"string"},"type":"array"},"businessStage":{"nullable":true,"type":"string"},"channelFocus":{"items":{"type":"string"},"type":"array"},"clientId":{"type":"string"},"communicationDonts":{"items":{"type":"string"},"type":"array"},"communicationDos":{"items":{"type":"string"},"type":"array"},"communicationGuidelines":{"nullable":true,"type":"string"},"communicationStyle":{"enum":["formal","semiformal","informal","technical","friendly"],"nullable":true,"type":"string"},"companyDescription":{"nullable":true,"type":"string"},"competitiveAdvantages":{"items":{"type":"string"},"type":"array"},"contentMaturity":{"nullable":true,"type":"string"},"definitions":{"items":{"properties":{"definition":{"type":"string"},"term":{"type":"string"}},"type":"object"},"type":"array"},"differentiators":{"nullable":true,"type":"string"},"hasCatalog":{"nullable":true,"type":"boolean"},"hasOnlineCheckout":{"nullable":true,"type":"boolean"},"hasSalesTeam":{"nullable":true,"type":"boolean"},"industry":{"nullable":true,"type":"string"},"industryCategory":{"nullable":true,"type":"string"},"mainProducts":{"nullable":true,"type":"string"},"missionStatement":{"nullable":true,"type":"string"},"needsAppointments":{"nullable":true,"type":"boolean"},"paidMediaMaturity":{"nullable":true,"type":"string"},"primaryGoal":{"nullable":true,"type":"string"},"salesMotion":{"nullable":true,"type":"string"},"targetMarketSummary":{"nullable":true,"type":"string"},"toneOfVoice":{"nullable":true,"type":"string"},"valueProposition":{"nullable":true,"type":"string"},"visionStatement":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/CreateOfferUnitRequest

```json
{"properties":{"description":{"type":"string"},"name":{"type":"string"},"parentUnitId":{"type":"string"},"slug":{"type":"string"},"unitType":{"enum":["product","sub_product","module","plugin","add_on","service","sub_service"],"type":"string"}},"required":["name","unitType"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/OfferUnit

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"name":{"type":"string"},"parentUnitId":{"nullable":true,"type":"string"},"slug":{"type":"string"},"status":{"enum":["active","archived"],"type":"string"},"unitType":{"enum":["product","sub_product","module","plugin","add_on","service","sub_service"],"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/SaveBrandFontsRequest

```json
{"properties":{"expectedUpdatedAt":{"type":"number"},"fonts":{"items":{"$ref":"#/components/schemas/BrandFont"},"type":"array"}},"required":["fonts"],"type":"object"}
```

## #/components/schemas/SaveBrandPaletteRequest

```json
{"properties":{"colors":{"items":{"$ref":"#/components/schemas/BrandColor"},"type":"array"},"expectedUpdatedAt":{"type":"number"}},"required":["colors"],"type":"object"}
```

## #/components/schemas/UpdateBrandProfileRequest

```json
{"allOf":[{"$ref":"#/components/schemas/UpdateBusinessContextRequest"}]}
```

## #/components/schemas/UpdateBusinessContextRequest

```json
{"properties":{"aliases":{"items":{"type":"string"},"type":"array"},"audienceType":{"type":"string"},"brandKeywords":{"items":{"type":"string"},"type":"array"},"businessStage":{"type":"string"},"channelFocus":{"items":{"type":"string"},"type":"array"},"communicationDonts":{"items":{"type":"string"},"type":"array"},"communicationDos":{"items":{"type":"string"},"type":"array"},"communicationGuidelines":{"type":"string"},"communicationStyle":{"enum":["formal","semiformal","informal","technical","friendly"],"type":"string"},"companyDescription":{"type":"string"},"competitiveAdvantages":{"items":{"type":"string"},"type":"array"},"contentMaturity":{"type":"string"},"definitions":{"items":{"properties":{"definition":{"type":"string"},"term":{"type":"string"}},"type":"object"},"type":"array"},"differentiators":{"type":"string"},"hasCatalog":{"type":"boolean"},"hasOnlineCheckout":{"type":"boolean"},"hasSalesTeam":{"type":"boolean"},"industry":{"type":"string"},"industryCategory":{"type":"string"},"mainProducts":{"type":"string"},"missionStatement":{"type":"string"},"needsAppointments":{"type":"boolean"},"paidMediaMaturity":{"type":"string"},"primaryGoal":{"type":"string"},"salesMotion":{"type":"string"},"targetMarketSummary":{"type":"string"},"toneOfVoice":{"type":"string"},"valueProposition":{"type":"string"},"visionStatement":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateOfferUnitRequest

```json
{"properties":{"description":{"type":"string"},"name":{"type":"string"},"parentUnitId":{"nullable":true,"type":"string"},"slug":{"type":"string"},"status":{"enum":["active","archived"],"type":"string"},"unitType":{"enum":["product","sub_product","module","plugin","add_on","service","sub_service"],"type":"string"}},"type":"object"}
```
