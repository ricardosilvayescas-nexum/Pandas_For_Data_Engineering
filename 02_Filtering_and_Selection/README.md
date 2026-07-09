# Pandas - Filtering and Selection

## Objetivo

Aprender a filtrar, ordenar, seleccionar y modificar información utilizando Pandas, aplicando operaciones equivalentes a las cláusulas más utilizadas de SQL.

---

## Tecnologías

- Python
- Pandas
- Jupyter Notebook

---

## Conceptos aprendidos

- Filtrado de registros
- Operadores lógicos (`&`, `|`)
- Selección de columnas
- `sort_values()`
- `loc[]`
- `isin()`
- Operaciones vectorizadas

---

## Equivalencia con SQL

| SQL | Pandas |
|------|---------|
| WHERE | `df[condición]` |
| AND | `&` |
| OR | `\|` |
| IN | `isin()` |
| ORDER BY | `sort_values()` |
| SELECT columnas | `df[[...]]` |
| UPDATE | `loc[]` |

---

## Resultado

Se desarrollaron consultas sobre un conjunto de datos simulando escenarios reales de negocio, aplicando filtros, selección de columnas, ordenamientos y actualización de registros sin utilizar ciclos `for`.

---

## Competencias desarrolladas

- Manipulación de DataFrames
- Filtrado eficiente de información
- Optimización de consultas
- Transformación de datos
- Pensamiento orientado a análisis de datos