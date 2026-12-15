<!-- Generated from OpenAPI by scripts/api_reference.py -->
# market-insights

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/BenchmarkGroup"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Grupos de Benchmark"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Grupos de Benchmark","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateBenchmarkGroupRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Grupos de Benchmar creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Grupos de Benchmar","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/bulk

```json
{"requestBody":{"content":{"application/json":{"schema":{"properties":{"action":{"enum":["remove","restore","permanentDelete"],"type":"string"},"ids":{"items":{"type":"string"},"type":"array"}},"required":["action","ids"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción bulk ejecutada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Acciones bulk sobre grupos de benchmark","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/BenchmarkMetric"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Métricas de Benchmark"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Métricas de Benchmark","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateBenchmarkMetricRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Métricas de Benchmar creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Métricas de Benchmar","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics/bulk

```json
{"requestBody":{"content":{"application/json":{"schema":{"properties":{"action":{"enum":["remove","restore","permanentDelete"],"type":"string"},"ids":{"items":{"type":"string"},"type":"array"}},"required":["action","ids"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción bulk ejecutada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Acciones bulk sobre métricas de benchmark","tags":["Market Insights"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics/{metricId}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Métricas de Benchmar eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Métricas de Benchmar","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics/{metricId}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BenchmarkMetric"}},"type":"object"}}},"description":"Métricas de Benchmar encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Métricas de Benchmar","tags":["Market Insights"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics/{metricId}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateBenchmarkMetricRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Métricas de Benchmar actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Métricas de Benchmar","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{groupId}/metrics/{metricId}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"in":"path","name":"groupId","required":true,"schema":{"type":"string"}},{"in":"path","name":"metricId","required":true,"schema":{"type":"string"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Métrica restaurada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar métrica eliminada","tags":["Market Insights"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Grupos de Benchmar eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Grupos de Benchmar","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/BenchmarkGroup"}},"type":"object"}}},"description":"Grupos de Benchmar encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Grupos de Benchmar","tags":["Market Insights"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateBenchmarkGroupRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Grupos de Benchmar actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Grupos de Benchmar","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/benchmarks/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Grupo restaurado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar grupo de benchmark eliminado","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/CompetitorProfile"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Competidores"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Competidores","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateCompetitorRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Competidore creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Competidore","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors/bulk

```json
{"requestBody":{"content":{"application/json":{"schema":{"properties":{"action":{"enum":["remove","restore","permanentDelete"],"type":"string"},"ids":{"items":{"type":"string"},"type":"array"}},"required":["action","ids"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción bulk ejecutada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Acciones bulk sobre competidores","tags":["Market Insights"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Competidore eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Competidore","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/CompetitorProfile"}},"type":"object"}}},"description":"Competidore encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Competidore","tags":["Market Insights"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateCompetitorRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Competidore actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Competidore","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/competitors/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Competidor restaurado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar competidor eliminado","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals

```json
{"parameters":[{"in":"query","name":"limit","schema":{"default":20,"type":"integer"}},{"in":"query","name":"page","schema":{"default":1,"type":"integer"}}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"items":{"$ref":"#/components/schemas/MarketSignal"},"type":"array"},"total":{"type":"integer"}},"type":"object"}}},"description":"Lista de Señales de Mercado"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Listar Señales de Mercado","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/CreateMarketSignalRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Señales de Mercad creado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Crear Señales de Mercad","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals/bulk

```json
{"requestBody":{"content":{"application/json":{"schema":{"properties":{"action":{"enum":["remove","restore","permanentDelete","update_status"],"type":"string"},"ids":{"items":{"type":"string"},"type":"array"},"status":{"enum":["new","reviewing","actionable","dismissed"],"type":"string"}},"required":["action","ids"],"type":"object"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Acción bulk ejecutada"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Acciones bulk sobre señales de mercado","tags":["Market Insights"]}
```

## DELETE /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Señales de Mercad eliminado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Eliminar Señales de Mercad","tags":["Market Insights"]}
```

## GET /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals/{id}

```json
{"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"$ref":"#/components/schemas/MarketSignal"}},"type":"object"}}},"description":"Señales de Mercad encontrado/a"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Obtener Señales de Mercad","tags":["Market Insights"]}
```

## PATCH /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals/{id}

```json
{"requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/UpdateMarketSignalRequest"}}},"required":true},"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Señales de Mercad actualizado/a"},"400":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Datos inválidos"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Actualizar Señales de Mercad","tags":["Market Insights"]}
```

## POST /api/v1/organizations/{orgId}/clients/{clientId}/market-insights/signals/{id}/restore

```json
{"parameters":[{"$ref":"#/components/parameters/orgId"},{"$ref":"#/components/parameters/clientId"},{"$ref":"#/components/parameters/resourceId"}],"responses":{"200":{"content":{"application/json":{"schema":{"properties":{"data":{"properties":{"id":{"type":"string"}},"type":"object"}},"type":"object"}}},"description":"Señal restaurada"},"401":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"API Key inválida o ausente"},"403":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Sin permiso para este recurso"},"404":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Error"}}},"description":"Recurso no encontrado"}},"summary":"Restaurar señal eliminada","tags":["Market Insights"]}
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

## #/components/schemas/BenchmarkGroup

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"competitorIds":{"items":{"type":"string"},"type":"array"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"isDeleted":{"nullable":true,"type":"boolean"},"name":{"type":"string"},"organizationId":{"type":"string"},"type":{"enum":["direct_competitors","category_peers","agency_reference","custom"],"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/BenchmarkMetric

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"config":{"$ref":"#/components/schemas/BenchmarkMetricConfig","nullable":true},"createdAt":{"type":"integer"},"groupId":{"type":"string"},"isDeleted":{"nullable":true,"type":"boolean"},"metricType":{"enum":["number","text","select","multiselect","rating","presence","url","country","region"],"type":"string"},"name":{"type":"string"},"options":{"description":"Allowed options for select/multiselect metrics","items":{"type":"string"},"nullable":true,"type":"array"},"organizationId":{"type":"string"},"unit":{"nullable":true,"type":"string"},"updatedAt":{"type":"integer"},"values":{"items":{"$ref":"#/components/schemas/BenchmarkMetricValue"},"type":"array"}},"type":"object"}
```

## #/components/schemas/BenchmarkMetricConfig

```json
{"properties":{"allowDecimals":{"description":"If false, only integers are accepted","nullable":true,"type":"boolean"},"format":{"description":"Display format for number metrics","enum":["number","percent"],"nullable":true,"type":"string"},"max":{"description":"Maximum allowed numeric value","nullable":true,"type":"number"},"min":{"description":"Minimum allowed numeric value","nullable":true,"type":"number"},"multiple":{"description":"For region metrics: allow multiple selections","nullable":true,"type":"boolean"}},"type":"object"}
```

## #/components/schemas/BenchmarkMetricValue

```json
{"properties":{"capturedAt":{"type":"integer"},"competitorId":{"description":"Omit for the client's own value","nullable":true,"type":"string"},"confidence":{"enum":["high","medium","low"],"nullable":true,"type":"string"},"source":{"nullable":true,"type":"string"},"value":{"description":"Scalar value (number metrics must be numeric strings; rating must be 1-5)","type":"string"},"valueList":{"description":"For multiselect/country/region-multi metrics. Country values are ISO 3166 alpha-2 codes; region values are region codes","items":{"type":"string"},"nullable":true,"type":"array"}},"type":"object"}
```

## #/components/schemas/CompetitorProfile

```json
{"properties":{"_id":{"type":"string"},"category":{"enum":["direct","indirect","substitute"],"nullable":true,"type":"string"},"clientId":{"type":"string"},"competitionChannels":{"items":{"type":"string"},"nullable":true,"type":"array"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"domain":{"nullable":true,"type":"string"},"isDeleted":{"nullable":true,"type":"boolean"},"name":{"type":"string"},"niche":{"nullable":true,"type":"string"},"notes":{"nullable":true,"type":"string"},"organizationId":{"type":"string"},"serviceOverlap":{"items":{"type":"string"},"nullable":true,"type":"array"},"strengths":{"items":{"type":"string"},"nullable":true,"type":"array"},"tags":{"items":{"type":"string"},"type":"array"},"targetMarket":{"nullable":true,"type":"string"},"updatedAt":{"type":"integer"},"url":{"nullable":true,"type":"string"},"weaknesses":{"items":{"type":"string"},"nullable":true,"type":"array"}},"type":"object"}
```

## #/components/schemas/CreateBenchmarkGroupRequest

```json
{"properties":{"competitorIds":{"items":{"type":"string"},"type":"array"},"description":{"type":"string"},"name":{"type":"string"},"type":{"enum":["direct_competitors","category_peers","agency_reference","custom"],"type":"string"}},"required":["name","type"],"type":"object"}
```

## #/components/schemas/CreateBenchmarkMetricRequest

```json
{"properties":{"config":{"$ref":"#/components/schemas/BenchmarkMetricConfig"},"group":{"type":"string"},"metricType":{"enum":["number","text","select","multiselect","rating","presence","url","country","region"],"type":"string"},"name":{"type":"string"},"options":{"items":{"type":"string"},"type":"array"},"unit":{"type":"string"},"values":{"items":{"$ref":"#/components/schemas/BenchmarkMetricValue"},"type":"array"}},"required":["name","metricType"],"type":"object"}
```

## #/components/schemas/CreateCompetitorRequest

```json
{"properties":{"category":{"enum":["direct","indirect","substitute"],"type":"string"},"competitionChannels":{"items":{"type":"string"},"type":"array"},"description":{"type":"string"},"domain":{"type":"string"},"name":{"type":"string"},"niche":{"type":"string"},"notes":{"type":"string"},"serviceOverlap":{"items":{"type":"string"},"type":"array"},"strengths":{"items":{"type":"string"},"type":"array"},"tags":{"items":{"type":"string"},"type":"array"},"targetMarket":{"type":"string"},"url":{"type":"string"},"weaknesses":{"items":{"type":"string"},"type":"array"}},"required":["name"],"type":"object"}
```

## #/components/schemas/CreateMarketSignalRequest

```json
{"properties":{"competitorId":{"type":"string"},"description":{"type":"string"},"detectedAt":{"type":"integer"},"notes":{"type":"string"},"severity":{"enum":["info","warning","opportunity","threat"],"type":"string"},"signalType":{"enum":["launch","content_change","pricing_change","channel_move","hiring","partnership","other"],"type":"string"},"source":{"type":"string"},"title":{"type":"string"}},"required":["title","signalType","severity"],"type":"object"}
```

## #/components/schemas/Error

```json
{"properties":{"code":{"enum":["UNAUTHORIZED","FORBIDDEN","NOT_FOUND","BAD_REQUEST","CONFLICT","INTERNAL_ERROR","PR_OPPORTUNITY_NOT_FOUND","PR_STAGE_REQUIRES_DATE","PR_STAGE_REQUIRES_PUBLICATION_EVIDENCE","PR_STAGE_REQUIRES_LINKED_CONTENT","PR_INVALID_CONTACT_IDS","PR_INVALID_COMPANY_IDS","PR_INVALID_ASSET_IDS","PR_INVALID_LINKED_BRIEF_IDS","PR_INVALID_LINKED_SOCIAL_IDS","PR_INVALID_LINKED_WEBSITE_IDS"],"type":"string"},"details":{"additionalProperties":true,"type":"object"},"error":{"type":"string"}},"type":"object"}
```

## #/components/schemas/MarketSignal

```json
{"properties":{"_id":{"type":"string"},"clientId":{"type":"string"},"competitorId":{"nullable":true,"type":"string"},"createdAt":{"type":"integer"},"description":{"nullable":true,"type":"string"},"detectedAt":{"nullable":true,"type":"integer"},"isDeleted":{"nullable":true,"type":"boolean"},"notes":{"nullable":true,"type":"string"},"organizationId":{"type":"string"},"severity":{"enum":["info","warning","opportunity","threat"],"type":"string"},"signalType":{"enum":["launch","content_change","pricing_change","channel_move","hiring","partnership","other"],"type":"string"},"source":{"nullable":true,"type":"string"},"status":{"enum":["new","reviewing","actionable","dismissed"],"type":"string"},"title":{"type":"string"},"updatedAt":{"type":"integer"}},"type":"object"}
```

## #/components/schemas/UpdateBenchmarkGroupRequest

```json
{"properties":{"competitorIds":{"items":{"type":"string"},"type":"array"},"description":{"type":"string"},"name":{"type":"string"},"type":{"enum":["direct_competitors","category_peers","agency_reference","custom"],"type":"string"}},"type":"object"}
```

## #/components/schemas/UpdateBenchmarkMetricRequest

```json
{"properties":{"config":{"$ref":"#/components/schemas/BenchmarkMetricConfig"},"group":{"type":"string"},"metricType":{"enum":["number","text","select","multiselect","rating","presence","url","country","region"],"type":"string"},"name":{"type":"string"},"options":{"items":{"type":"string"},"type":"array"},"unit":{"type":"string"},"values":{"items":{"$ref":"#/components/schemas/BenchmarkMetricValue"},"type":"array"}},"type":"object"}
```

## #/components/schemas/UpdateCompetitorRequest

```json
{"properties":{"category":{"enum":["direct","indirect","substitute"],"type":"string"},"competitionChannels":{"items":{"type":"string"},"type":"array"},"description":{"type":"string"},"domain":{"type":"string"},"name":{"type":"string"},"niche":{"type":"string"},"notes":{"type":"string"},"serviceOverlap":{"items":{"type":"string"},"type":"array"},"strengths":{"items":{"type":"string"},"type":"array"},"tags":{"items":{"type":"string"},"type":"array"},"targetMarket":{"type":"string"},"url":{"type":"string"},"weaknesses":{"items":{"type":"string"},"type":"array"}},"type":"object"}
```

## #/components/schemas/UpdateMarketSignalRequest

```json
{"properties":{"competitorId":{"type":"string"},"description":{"type":"string"},"detectedAt":{"type":"integer"},"notes":{"type":"string"},"severity":{"enum":["info","warning","opportunity","threat"],"type":"string"},"signalType":{"enum":["launch","content_change","pricing_change","channel_move","hiring","partnership","other"],"type":"string"},"source":{"type":"string"},"status":{"enum":["new","reviewing","actionable","dismissed"],"type":"string"},"title":{"type":"string"}},"type":"object"}
```
