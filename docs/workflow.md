# Flujo operativo

```mermaid
flowchart LR
    A[Necesidad PC-AAAA-NNNN] --> B[Cotizaciones]
    B --> C[Comparación]
    C --> D[Selección justificada]
    D --> E[Negociación]
    E --> F[Orden OC-AAAA-NNNN]
    F --> G[Seguimiento]
    G --> H[Recepción]
    H --> I[Inventario automático]
    H --> J[Incidencia si aplica]
    I --> K[Pago operativo]
    K --> L[Cierre con checklist]
    L --> M[Indicadores y evidencia]
    F -.-> N[Cancelación]
    H -.-> O[Recepción parcial]
    G -.-> P[Retraso]
```

## Estados del expediente

`borrador`, `pendiente_cotizacion`, `cotizando`, `evaluacion`, `negociacion`,
`proveedor_seleccionado`, `orden_emitida`, `seguimiento`,
`recepcion_parcial`, `recibido`, `pendiente_pago`, `completado` y `cancelado`.

El cierre no se ejecuta mediante un cambio arbitrario de estado. La aplicación
verifica proveedor, orden, recepción, incidencias y pago cuando corresponda.

## Reglas de continuidad

- La cotización seleccionada alimenta la negociación y la orden.
- La orden se relaciona con el expediente y no se genera dos veces.
- La recepción aceptada genera una entrada de inventario con origen.
- Los pagos conservan obligación, aplicaciones y saldo.
- Cada operación crítica deja un evento en el historial del expediente.
