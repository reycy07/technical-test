# Dashboard de Power BI

Esta carpeta contiene el dashboard final de Power BI como Power BI Project (`dashboard.pbip`). Las carpetas `.Report` y `.SemanticModel` son definiciones fuente pensadas para versionarse y revisarse.

## Cobertura de requisitos

| Requisito del PDF | Estado | Evidencia |
|----------------------|--------|----------|
| Gráfico de ventas por categoría | Cubierto | `bar_categoria` es un gráfico de columnas agrupadas por `target_db productos.categoria` y valorizado con `target_db ventas.Ingresos Totales` |
| Categorías por mes | Cubierto | `line_tiempo` es un gráfico de líneas que usa `target_db ventas.fecha_venta`, leyenda por categoría e `Ingresos Totales` |
| Cliente con mayor compra | Cubierto | `card_unidades` muestra `Top Cliente Nombre`; `card_ticket` muestra `Ingresos Top Cliente` |

## Fuente de datos

El modelo semántico importa desde la base de datos destino del ETL:

| Configuración | Valor |
|---------|-------|
| Servidor | `localhost:3308` |
| Base de datos | `target_db` |
| Tablas | `clientes`, `productos`, `ventas` |

El dashboard espera que el stack de Docker Compose haya poblado la base de datos destino antes de refrescar los datos en Power BI Desktop.

## Notas de control de versiones

Versionar las definiciones `.pbip`, `.Report` y `.SemanticModel`. No versionar artefactos locales o de caché de Power BI como `.pbi/localSettings.json`, `.pbi/editorSettings.json` o `.pbi/cache.abf`.
