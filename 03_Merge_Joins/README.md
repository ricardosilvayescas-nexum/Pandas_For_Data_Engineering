# Pandas - Merge and Joins

## Objetivo

Aprender a combinar múltiples conjuntos de datos mediante la función `merge()` de Pandas, comprendiendo su equivalencia con las operaciones JOIN utilizadas en bases de datos relacionales.

---

## Tecnologías

- Python
- Pandas
- Jupyter Notebook

---

## Conceptos aprendidos

- `pd.merge()`
- INNER JOIN
- LEFT JOIN
- RIGHT JOIN
- OUTER JOIN
- Relaciones entre DataFrames
- Integración de información

---

## Equivalencia con SQL

| SQL | Pandas |
|------|---------|
| INNER JOIN | `merge(..., how="inner")` |
| LEFT JOIN | `merge(..., how="left")` |
| RIGHT JOIN | `merge(..., how="right")` |
| FULL OUTER JOIN | `merge(..., how="outer")` |

---

## Resultado

Se integraron múltiples DataFrames para construir un reporte consolidado, aplicando diferentes tipos de JOIN y comprendiendo cómo relacionar información de distintas fuentes, tal como ocurre en procesos ETL y proyectos de Ingeniería de Datos.

---

## Competencias desarrolladas

- Modelado relacional
- Integración de datos
- Construcción de reportes
- Preparación de datos para análisis
- Bases para procesos ETL