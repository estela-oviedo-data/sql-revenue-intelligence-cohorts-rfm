# Arquitectura

## Modelo de datos

```
customers (1) ───< orders (1) ───< order_items >─── (1) products
```

- `customers`: país, canal de adquisición, fecha de alta.
- `orders`: estado `completed` / `cancelled` (los cancelados se excluyen del ingreso).
- `order_items`: cantidad y precio unitario **al momento de la compra** (no se recalcula con el precio actual).
- `v_order_revenue`: vista base con el ingreso por pedido completado. Todas las consultas parten de aquí → una sola definición de "ingreso".

## Decisiones de diseño

| Decisión | Por qué |
|---|---|
| Una vista base única | Evita que cada análisis calcule el ingreso distinto (fuente única de verdad). |
| Fecha de referencia fija en RFM (`params`) | Resultados reproducibles; en producción se reemplaza por `DATE('now')`. |
| SQLite | Cero instalación para quien clona el repo; las consultas usan SQL estándar con funciones de ventana. |
| Tests sobre invariantes de negocio | Validan la lógica, no valores puntuales, así siguen siendo válidos con otros datos. |

## Portabilidad

| SQLite | PostgreSQL | SQL Server |
|---|---|---|
| `strftime('%Y-%m', d)` | `to_char(d, 'YYYY-MM')` | `FORMAT(d, 'yyyy-MM')` |
| `julianday(a) - julianday(b)` | `a - b` | `DATEDIFF(day, b, a)` |
