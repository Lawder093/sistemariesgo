# Indicadores y evaluación

## Indicadores operativos

Los indicadores se calculan con registros existentes y una fecha de corte:

- monto y cantidad de compras vencidas;
- procesos abiertos por estado;
- incidencias abiertas;
- pagos vencidos con saldo positivo;
- inventario bajo y rezagado;
- calidad de datos aprobada por QA.

## Evaluación antes/después

La pantalla `Evaluación` registra una observación real con tarea, método,
fecha, duración en segundos, errores y responsable. Para cada tarea y método
calcula `n`, media, mediana, mínimo, máximo y desviación estándar cuando hay al
menos dos observaciones.

Con ambas muestras disponibles:

```text
reducción de tiempo = (media manual - media sistema) / media manual × 100
```

Si no existe muestra o la media manual es cero, se muestra `N/D`. La aplicación
no genera mediciones ni afirma reducción de tiempos sin registros reales.

## Exportaciones

- `/api/exportar/metricas.csv`: indicadores del periodo de corte y su `n`.
- `/api/exportar/evaluacion.csv`: comparación por tarea, método, muestra,
  medias, reducción y tasa de error.

Las exportaciones sirven como evidencia para el capítulo de evaluación, pero no
sustituyen el diseño de la muestra ni la observación del proceso.
