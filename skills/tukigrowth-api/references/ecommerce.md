<!-- Generated from OpenAPI by scripts/api_reference.py -->
# ecommerce

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/categories

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/ProductCategory"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Categorías"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Categorías","tags":["Ecommerce"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/categories

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateCategoryRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Categoría creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Categoría","tags":["Ecommerce"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/categories/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Categoría eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Categoría","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/categories/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/ProductCategory"}},"type":"object"}}},"description":"Categoría encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Categoría","tags":["Ecommerce"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/categories/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateCategoryRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Categoría actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Categoría","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/customers

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Customer"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Clientes E-commerce"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Clientes E-commerce","tags":["Ecommerce"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/customers

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateCustomerRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Clientes E-commerc creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Clientes E-commerc","tags":["Ecommerce"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/customers/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Clientes E-commerc eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Clientes E-commerc","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/customers/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Customer"}},"type":"object"}}},"description":"Clientes E-commerc encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Clientes E-commerc","tags":["Ecommerce"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/customers/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateCustomerRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Clientes E-commerc actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Clientes E-commerc","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/orders

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Order"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Pedidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Pedidos","tags":["Ecommerce"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/orders

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateOrderRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pedido creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Pedido","tags":["Ecommerce"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/orders/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pedido eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Pedido","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/orders/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Order"}},"type":"object"}}},"description":"Pedido encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Pedido","tags":["Ecommerce"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/orders/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateOrderRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Pedido actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Pedido","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Product"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Productos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Productos","tags":["Ecommerce"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateProductRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Producto creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Producto","tags":["Ecommerce"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Producto eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Producto","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/Product"}},"type":"object"}}},"description":"Producto encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Producto","tags":["Ecommerce"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateProductRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Producto actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Producto","tags":["Ecommerce"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/Comment"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Comentarios del producto"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar comentarios del producto","tags":["Ecommerce"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/ecommerce/products/{id}/comments

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"requestBody":{"content":{"application/json":{"schema":{"properties":{"body":{"type":"string"},"parentId":{"type":"string"}},"required":["body"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Comentario creado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear comentario en producto","tags":["Ecommerce"]}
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

## #/components/schemas/Comment

```json
{"properties":{"_id":{"type":"string"},"body":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"isResolved":{"type":"boolean"},"parentId":{"nullable":true,"type":"string"},"recordId":{"type":"string"},"tableName":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/CreateCategoryRequest

```json
{"properties":{"description":{"type":"string"},"externalId":{"type":"string"},"externalPlatform":{"type":"string"},"name":{"type":"string"},"parentId":{"type":"string"},"slug":{"type":"string"}},"required":["name","slug"],"type":"object"}
```

## #/components/schemas/CreateCustomerRequest

```json
{"properties":{"city":{"type":"string"},"country":{"type":"string"},"email":{"format":"email","type":"string"},"externalId":{"type":"string"},"firstName":{"type":"string"},"lastName":{"type":"string"},"phone":{"type":"string"}},"required":["email"],"type":"object"}
```

## #/components/schemas/CreateOrderRequest

```json
{"properties":{"currency":{"type":"string"},"customerId":{"type":"string"},"externalOrderId":{"type":"string"},"items":{"items":{"properties":{"productId":{"type":"string"},"quantity":{"type":"integer"},"unitPrice":{"type":"number"}},"required":["quantity","unitPrice"],"type":"object"},"type":"array"},"orderDate":{"type":"integer"},"status":{"enum":["pending","processing","completed","cancelled","refunded"],"type":"string"},"totalAmount":{"type":"number"}},"required":["orderDate","status","totalAmount","items"],"type":"object"}
```

## #/components/schemas/CreateProductRequest

```json
{"properties":{"categoryId":{"type":"string"},"currency":{"type":"string"},"description":{"type":"string"},"externalId":{"type":"string"},"externalPlatform":{"type":"string"},"focusKeyword":{"type":"string"},"industry":{"type":"string"},"name":{"type":"string"},"price":{"type":"number"},"rating":{"type":"number"},"rawContent":{"type":"string"},"reviewCount":{"type":"integer"},"seoDescription":{"type":"string"},"seoTitle":{"type":"string"},"sku":{"type":"string"},"status":{"enum":["draft","active","inactive","archived"],"type":"string"},"variant":{"type":"string"}},"required":["name","price","status"],"type":"object"}
```

## #/components/schemas/Customer

```json
{"properties":{"_id":{"type":"string"},"city":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"country":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"email":{"format":"email","type":"string"},"externalId":{"nullable":true,"type":"string"},"firstName":{"nullable":true,"type":"string"},"lastName":{"nullable":true,"type":"string"},"phone":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/Order

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"currency":{"type":"string"},"customerId":{"nullable":true,"type":"string"},"externalOrderId":{"nullable":true,"type":"string"},"orderDate":{"type":"integer"},"status":{"enum":["pending","processing","completed","cancelled","refunded"],"type":"string"},"totalAmount":{"type":"number"}},"type":"object"}
```

## #/components/schemas/Product

```json
{"properties":{"_id":{"type":"string"},"categoryId":{"nullable":true,"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"currency":{"type":"string"},"description":{"nullable":true,"type":"string"},"externalId":{"nullable":true,"type":"string"},"externalPlatform":{"nullable":true,"type":"string"},"focusKeyword":{"nullable":true,"type":"string"},"industry":{"nullable":true,"type":"string"},"name":{"type":"string"},"price":{"type":"number"},"rating":{"nullable":true,"type":"number"},"rawContent":{"nullable":true,"type":"string"},"reviewCount":{"nullable":true,"type":"integer"},"seoDescription":{"nullable":true,"type":"string"},"seoTitle":{"nullable":true,"type":"string"},"sku":{"nullable":true,"type":"string"},"status":{"enum":["draft","active","inactive","archived"],"type":"string"},"variant":{"nullable":true,"type":"string"}},"type":"object"}
```

## #/components/schemas/ProductCategory

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"externalId":{"nullable":true,"type":"string"},"externalPlatform":{"nullable":true,"type":"string"},"name":{"type":"string"},"parentId":{"nullable":true,"type":"string"},"slug":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateCategoryRequest

```json
{"properties":{"description":{"type":"string"},"externalId":{"type":"string"},"externalPlatform":{"type":"string"},"name":{"type":"string"},"parentId":{"type":"string"},"slug":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateCustomerRequest

```json
{"properties":{"city":{"type":"string"},"country":{"type":"string"},"email":{"format":"email","type":"string"},"externalId":{"type":"string"},"firstName":{"type":"string"},"lastName":{"type":"string"},"phone":{"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateOrderRequest

```json
{"properties":{"currency":{"type":"string"},"externalOrderId":{"type":"string"},"orderDate":{"type":"integer"},"status":{"enum":["pending","processing","completed","cancelled","refunded"],"type":"string"},"totalAmount":{"type":"number"}},"type":"object"}
```

## #/components/schemas/UpdateProductRequest

```json
{"properties":{"categoryId":{"type":"string"},"currency":{"type":"string"},"description":{"type":"string"},"externalId":{"type":"string"},"externalPlatform":{"type":"string"},"focusKeyword":{"type":"string"},"industry":{"type":"string"},"name":{"type":"string"},"price":{"type":"number"},"rating":{"type":"number"},"rawContent":{"type":"string"},"reviewCount":{"type":"integer"},"seoDescription":{"type":"string"},"seoTitle":{"type":"string"},"sku":{"type":"string"},"status":{"enum":["draft","active","inactive","archived"],"type":"string"},"variant":{"type":"string"}},"type":"object"}
```
