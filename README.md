# Sistema Profesional de Compras y Logística Empresarial

Aplicación web desarrollada en Python con Flask para organizar el proceso de
compras y logística mediante expedientes trazables: necesidad, cotizaciones,
comparación, negociación, orden, seguimiento, recepción, inventario y pagos.
El sistema conserva el MVP y agrega el flujo integrado para operaciones nuevas.

## Tecnologías

- Python 3.x
- Flask
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Fetch API
- JSON como capa de persistencia

## Funciones del sistema

- Resumen operativo de compras y vencimientos por proveedor.
- Indicadores de atraso, frecuencia de vencimiento y monto vencido.
- Registro de nuevas compras desde interfaz web.
- Gestión de órdenes con partidas, cantidades, precios, impuestos y total calculado.
- Seguimiento de estados de orden y fecha de entrega.
- Visualización del estado de créditos `Vigente` y `Vencida`.
- Registro, edición, búsqueda y activación/desactivación de proveedores.
- Validación de teléfono, correo, días de crédito y duplicados.
- Módulo de inventario sin movimiento.
- Identificación de stock sin movimiento por más de 90 días.
- Cálculo de capital inmovilizado y valor en exceso.
- Consulta de existencias y alerta de existencia baja frente al mínimo.
- Registro de entradas y salidas con fecha, SKU, cantidad y observaciones.
- Ajustes de inventario con dirección explícita y origen trazable.
- Reconciliación de existencias contra movimientos cuando existe una línea base.
- Expedientes de compra con folio `PC-AAAA-NNNN`.
- Cotizaciones comparables con costo total, crédito, plazo y disponibilidad.
- Selección de proveedor con justificación obligatoria.
- Negociación registrada y orden generada desde la cotización seleccionada.
- Seguimiento, incidencias, recepciones parciales/completas y entrada automática al inventario.
- Obligaciones de pago y aplicaciones parciales o completas con saldo calculado.
- QA de proveedores, compras, inventario y expediente integrado.
- Navegación web unificada con diseño uniforme.

## Indicadores de seguimiento

El sistema no presenta un score predictivo de proveedores. Utiliza indicadores
operativos calculables con los registros disponibles:

- atraso promedio de compras vencidas;
- máximo atraso observado;
- frecuencia de facturas vencidas;
- monto vencido;
- monto total de compras.

La regla de atención es explícita:

- `Sin vencimientos`: no existen compras vencidas para el proveedor;
- `Requiere atención`: existe al menos una compra vencida.

Los indicadores se calculan respecto a una fecha de corte:

```text
Días restantes = Días de crédito - (Fecha de corte - Fecha de compra)
```

## Estructura del proyecto

```text
sistema_profesional_compras_riesgo/
├── data/
│   ├── compras.json
│   ├── inventario.json
│   └── proveedores.json
├── modules/
│   ├── __init__.py
│   ├── analisis.py
│   ├── gestion.py
│   ├── inventario.py
│   ├── evaluacion.py
│   ├── proceso.py
│   ├── qa.py
│   └── storage.py
├── templates/
│   ├── base.html
│   ├── compras.html
│   ├── index.html
│   ├── inventario.html
│   ├── proceso_detalle.html
│   ├── procesos.html
│   └── proveedores.html
├── tests/
│   ├── test_api.py
│   ├── test_analisis.py
│   ├── test_compras.py
│   ├── test_qa.py
│   ├── test_gestion.py
│   ├── test_inventario.py
│   └── test_proceso.py
├── docs/
│   ├── matriz_trazabilidad.md
│   ├── plantilla_medicion.md
│   ├── audit-before-refactor.md
│   ├── architecture.md
│   ├── workflow.md
│   ├── data-model.md
│   ├── testing.md
│   ├── metrics.md
│   ├── thesis-traceability.md
│   └── implementation-report.md
├── main.py
├── requirements.txt
└── README.md
```

## Módulos principales

### `main.py`

- Inicializa el servidor Flask.
- Define las rutas web y endpoints JSON.

### `modules/storage.py`

- Lee y escribe archivos JSON.
- Crea carpetas automáticamente si no existen.
- Maneja errores de persistencia.

### `modules/analisis.py`

- Calcula indicadores operativos de vencimiento por proveedor.
- Construye el resumen general.
- Resume procesos abiertos, incidencias y pagos vencidos.
- Ordena proveedores por monto vencido y atraso.

### `modules/gestion.py`

- Lista, registra, edita y cambia el estado de proveedores.
- Lista y registra órdenes de compra con partidas y totales consistentes.
- Actualiza el estado de las órdenes.
- Calcula el estado actual del crédito por compra.

### `modules/inventario.py`

- Consulta existencias y analiza inventario sin movimiento.
- Detecta materiales con más de 90 días sin movimiento.
- Calcula capital inmovilizado y valor en exceso.
- Registra entradas, salidas y ajustes sin permitir existencias negativas.
- Conserva un historial separado en `data/movimientos_inventario.json`.

### `modules/proceso.py`

- Mantiene expedientes con folio, estado, prioridad y eventos.
- Relaciona cotizaciones, selección, negociación y órdenes de compra.
- Registra seguimiento, incidencias y recepciones.
- Genera movimientos de entrada desde recepciones aceptadas.
- Calcula obligaciones, aplicaciones y saldos de pago.

### `modules/qa.py`

- Ejecuta validaciones de integridad sobre proveedores, compras, inventario y expedientes.
- Detecta duplicados, fechas inválidas o futuras, montos incorrectos y compras sin proveedor.
- Revisa relaciones entre procesos, cotizaciones, órdenes, recepciones e incidencias.
- Revisa totales de cotizaciones y saldos de pagos.
- Identifica referencias de los registros afectados para facilitar su corrección.
- Expone el resultado mediante `run_quality_assurance()` y `/api/qa`.

### `modules/evaluacion.py`

- Registra mediciones reales del método manual o del sistema.
- Calcula tamaño de muestra, media, mediana, mínimo, máximo y desviación estándar.
- Calcula reducción de tiempo sólo cuando existen ambas muestras.

## Rutas disponibles

### Vistas HTML

- `/` Resumen principal
- `/compras` Gestión de compras
- `/proveedores` Gestión de proveedores
- `/inventario` Inventario sin movimiento
- `/procesos` Expedientes integrados de compra
- `/procesos/<id>` Detalle de un expediente y sus etapas
- `/proveedores/<id>` Historial integrado del proveedor
- `/evaluacion` Evaluación antes/después
- `/buscar?q=...` Búsqueda global

### API JSON

- `/api/dashboard`
- `/api/compras`
- `/api/proveedores`
- `/api/proveedores/<id>`
- `/api/proveedores/<id>/estado`
- `/api/compras/<id>`
- `/api/compras/<id>/estado`
- `/api/inventario`
- `/api/inventario/movimientos`
- `/api/qa`
- `/api/procesos`
- `/api/procesos/<id>`
- `/api/procesos/<id>/cotizaciones`
- `/api/procesos/<id>/cotizaciones/<cotizacion_id>/seleccionar`
- `/api/procesos/<id>/negociaciones`
- `/api/procesos/<id>/orden`
- `/api/procesos/<id>/seguimiento`
- `/api/procesos/<id>/incidencias`
- `/api/procesos/<id>/recepciones`
- `/api/procesos/<id>/pagos`
- `/api/pagos/<id>/aplicar`
- `/api/proveedores/<id>/historial`
- `/api/procesos/<id>/cierre`
- `/api/procesos/<id>/cerrar`
- `/api/evaluacion`
- `/api/busqueda?q=...`
- `/api/exportar/metricas.csv`
- `/api/exportar/evaluacion.csv`

Los endpoints de indicadores aceptan opcionalmente `fecha_corte=AAAA-MM-DD`
(`/api/dashboard`, `/api/compras`, `/api/inventario` y `/api/qa`) para repetir
una consulta con una fecha de referencia explícita.

## Cómo ejecutar el proyecto

Desde Terminal, entrar primero a la carpeta del proyecto:

```bash
cd /Users/lawder/Desktop/sistema_profesional_compras_riesgo
```

Crear el entorno e instalar dependencias:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

Iniciar servidor:

```bash
./.venv/bin/python main.py
```

Abrir en navegador:

```text
http://127.0.0.1:5001
```

La aplicación usa el puerto 5001 por defecto porque macOS puede reservar el
puerto 5000 para AirPlay Receiver. Si se necesita usar el puerto 5000 y está
libre, iniciar así:

```bash
PORT=5000 ./.venv/bin/python main.py
```

En ese caso, abrir `http://127.0.0.1:5000`.

Ejecutar pruebas:

```bash
./.venv/bin/python -m unittest discover -s tests -v
```

## Persistencia de datos

El sistema no utiliza base de datos relacional. Toda la información se guarda en archivos JSON dentro de la carpeta `data/`.

Archivos usados:

- `data/compras.json`
- `data/proveedores.json`
- `data/inventario.json`
- `data/movimientos_inventario.json` (se crea al registrar o revisar movimientos)
- `data/procesos_compra.json`
- `data/cotizaciones.json`
- `data/negociaciones.json`
- `data/seguimientos_compra.json`
- `data/incidencias.json`
- `data/recepciones.json`
- `data/pagos.json`
- `data/pagos_aplicados.json`
- `data/evaluaciones.json`

## Estado actual del proyecto

El sistema actualmente permite:

- Consultar el resumen de compras y vencimientos.
- Registrar, editar, buscar y activar/desactivar proveedores.
- Registrar órdenes con partidas y total calculado.
- Consultar y actualizar el estado de las órdenes.
- Crear expedientes, comparar cotizaciones y justificar la selección.
- Generar órdenes desde un expediente seleccionado.
- Registrar recepciones y actualizar existencias aceptadas.
- Registrar obligaciones y aplicaciones de pago con saldo.
- Revisar créditos por vencer o vencidos.
- Consultar inventario sin movimiento.
- Consultar existencias y registrar entradas o salidas.
- Revisar la calidad de los datos operativos.
- Registrar mediciones reales y exportar evidencia para evaluación.

La relación entre objetivos, funcionalidades, pruebas, evidencias y métricas
se documenta en `docs/matriz_trazabilidad.md`. Las métricas del proceso
anterior y posterior deben levantarse con datos reales; no se incluyen valores
inventados. La captura puede organizarse con `docs/plantilla_medicion.md`.

## Alcance y límites

Los pagos implementados son un registro operativo de obligaciones y
aplicaciones; no sustituyen una conciliación bancaria ni un sistema contable.
La aplicación no incluye autenticación ni pronósticos. Los indicadores se
calculan únicamente con los registros disponibles y las mediciones de mejora
del proceso deben levantarse con datos reales.
