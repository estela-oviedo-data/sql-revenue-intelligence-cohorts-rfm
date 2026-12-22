<div align="center">

# 📊 SQL Revenue Intelligence — Cohortes, RFM, LTV y Pareto

**Un kit de SQL avanzado que responde las 5 preguntas que todo equipo comercial hace cada mes.**

![SQL](https://img.shields.io/badge/SQL-Advanced-2563eb?style=for-the-badge&logo=postgresql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3.25+-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-passing-16a34a?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-gray?style=for-the-badge)

</div>

---

## 🎯 Problema que resuelve

Los equipos de negocio piden siempre lo mismo: *¿estamos reteniendo clientes?, ¿quiénes son los mejores?, ¿qué canal trae clientes más valiosos?, ¿qué productos sostienen el negocio?* Cada mes alguien lo rehace a mano en Excel, con errores y sin trazabilidad.

## 💡 Solución

Una librería de consultas SQL **documentadas, testeadas y reutilizables** sobre un modelo transaccional estándar (clientes, productos, pedidos, líneas). Se ejecuta con un comando y exporta resultados listos para Power BI, Excel o cualquier BI.

| # | Análisis | Pregunta de negocio | Técnicas SQL |
|---|----------|--------------------|--------------|
| 02 | Retención por cohortes | ¿Cuántos clientes vuelven mes a mes? | CTEs encadenadas, `FIRST_VALUE`, aritmética de fechas |
| 03 | Segmentación RFM | ¿Quiénes son Champions y quiénes están en riesgo? | `NTILE`, `CASE` con reglas de negocio |
| 04 | Crecimiento de ingresos | ¿Cómo evoluciona el ingreso? | `LAG`, promedio móvil con `ROWS BETWEEN`, YTD |
| 05 | LTV por canal y país | ¿Qué canal trae clientes más valiosos? | `LEFT JOIN`, `RANK` particionado |
| 06 | Pareto / ABC | ¿Qué productos generan el 80% del ingreso? | Suma acumulada con ventana, clasificación ABC |

## 🛠️ Tecnologías usadas

- **SQL** (dialecto SQLite, fácilmente portable a PostgreSQL / SQL Server / BigQuery)
- **Python 3.10+** (solo librería estándar para ejecutar; `pandas` + `matplotlib` para gráficos)
- **pytest** para validar la lógica de cada consulta

## ✅ Beneficios

- ⏱️ Reemplaza horas de trabajo manual mensual por **un comando**.
- 🧪 Cada consulta tiene **tests** que verifican su lógica (p. ej., la cohorte del mes 0 siempre es 100%).
- 🔁 Reutilizable: cambiá la base de datos y obtenés los mismos indicadores.
- 📤 Salida en CSV lista para conectar a **Power BI**.

## 📸 Capturas

| Retención por cohorte | Ingreso por segmento RFM |
|---|---|
| ![Cohortes](docs/cohort_heatmap.png) | ![RFM](docs/rfm_segments.png) |

## ⚙️ Instalación

```bash
git clone https://github.com/estela-oviedo-data/sql-revenue-intelligence-cohorts-rfm.git
cd sql-revenue-intelligence-cohorts-rfm
python -m venv .venv && source .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## ▶️ Uso

```bash
python data/generate_data.py      # 1. Crea una base de ejemplo realista (24 meses, ~2.000 clientes)
python run_analysis.py            # 2. Ejecuta los 5 análisis y exporta a outputs/*.csv
python make_charts.py             # 3. (Opcional) Genera los gráficos de docs/
pytest -q                         # 4. Valida la lógica
```

¿Querés usar tus propios datos? Cargá tus tablas con el esquema de [`sql/01_schema.sql`](sql/01_schema.sql) y ejecutá el paso 2.

## 🏗️ Arquitectura

Ver [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

```
data/generate_data.py ──► revenue.db ──► v_order_revenue (vista base)
                                              │
              ┌──────────┬──────────┬─────────┼──────────┐
              ▼          ▼          ▼         ▼          ▼
          Cohortes      RFM     Crecimiento   LTV      Pareto
              └──────────┴──── outputs/*.csv ─┴──────────┘ ──► Power BI / Excel
```

## 🗺️ Roadmap

- [x] 5 análisis core con tests
- [ ] Versión PostgreSQL y BigQuery de cada consulta
- [ ] Modelo dbt con documentación automática
- [ ] Dashboard Power BI conectado a `outputs/`
- [ ] Predicción de churn sobre los segmentos RFM

## 🤝 Contribuciones

¡Bienvenidas! Abrí un *issue* con tu idea o enviá un *pull request* desde una rama `feature/nombre-mejora`.

## 📬 Contacto

**Estela Oviedo** — Data Analytics · SQL · Power BI · Python · IA
[LinkedIn](https://www.linkedin.com/in/estela-oviedo-cortez-796303228) · [GitHub](https://github.com/estela-oviedo-data)

---
<sub>Licencia MIT · Los datos incluidos son sintéticos y generados por script.</sub>
