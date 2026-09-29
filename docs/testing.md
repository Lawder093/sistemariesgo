# Pruebas

## Ejecución

```bash
./.venv/bin/python -m unittest discover -s tests -v
```

## Cobertura funcional

- Validaciones y normalización de proveedores.
- Cálculo de partidas, impuestos y totales de órdenes.
- Indicadores de crédito y vencimiento.
- Entradas, salidas, ajustes y existencia negativa.
- Creación de expediente, cotización, comparación y selección justificada.
- Negociación, generación de orden y rechazo de orden duplicada.
- Recepción y movimiento automático de inventario.
- Obligación, saldo y aplicación parcial de pago.
- Mediciones, tamaños de muestra y reducción de tiempo.
- API, vistas principales, búsqueda y exportación.
- QA de registros, relaciones, totales y saldos.

La suite no crea proveedores, compras ni inventarios de demostración. Los
casos unitarios usan datos controlados o mocks y no representan resultados
operativos de la empresa.
