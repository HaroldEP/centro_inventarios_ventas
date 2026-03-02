# 🏪 Sistema de Inventario y Ventas

Un sistema completo de gestión de inventario y ventas desarrollado en **Python 3.11+** con **SQLite3**, sin dependencias externas obligatorias.

## ✨ Características

- **CRUD Completo**: Gestiona clientes, productos y métodos de pago
- **Sistema de Ventas Transaccional**: Crea ventas validando stock y con transacciones ACID
- **Reportes Avanzados**: Múltiples reportes SQL para análisis de datos
- **Generador de Datos**: Seed script para crear datos masivos de prueba
- **Exportación CSV**: Exporta reportes para análisis en Excel, R o Python
- **Interfaz CLI Interactiva**: Menú en consola fácil de usar
- **Base de Datos SQLite**: Portabilidad total, un solo archivo `ventas.db`

## 📋 Requisitos

- **Python 3.11+**
- **SQLite 3** (incluido en Python por defecto)
- Opcional: `pandas` para análisis avanzado
- Opcional: `faker` para generación de datos más realista (pero no necesario)

## 🚀 Instalación y Uso Rápido

### 1. Crear Base de Datos e Inicializar Tablas

```bash
python db.py
```

Esto crea el archivo `ventas.db` y todas las tablas necesarias.

### 2. Generar Datos Masivos (Seed)

```bash
# Con parámetros (valores por defecto: 100 clientes, 300 productos, 500 ventas)
python seed.py --clientes 200 --productos 500 --ventas 1500

# Con valores por defecto
python seed.py
```

### 3. Ejecutar Aplicación Principal

```bash
python app.py
```

Esto abre un menú interactivo donde puedes:
- ✏️ Crear/editar clientes, productos y métodos de pago
- 💳 Registrar ventas con validación de stock
- 📊 Ver reportes detallados
- 📤 Exportar datos a CSV

### 4. Exportar Reportes a CSV

Desde dentro de `app.py`, ve a **Análisis y Exportación** → **Exportar todos los reportes (CSV)**

O ejecuta directamente:

```bash
python analysis.py
```

Y selecciona la opción 1 para exportar todos los reportes.

## 📁 Estructura del Proyecto

```
centro_inventarios_ventas/
├── app.py                          # Menú interactivo principal
├── db.py                           # Gestión de BD y conexiones
├── repositories.py                 # CRUD y lógica de negocio
├── reports.py                      # Consultas SQL de reportes
├── seed.py                         # Generador de datos masivos
├── analysis.py                     # Análisis y exportación a CSV
├── README.md                       # Este archivo
└── ventas.db                       # Base de datos SQLite (se crea al ejecutar)
```

## 🗄️ Modelo de Base de Datos

### Tablas Principales

#### `clientes`
```sql
id_cliente INTEGER PRIMARY KEY AUTOINCREMENT
nombre TEXT NOT NULL
correo TEXT UNIQUE
ciudad TEXT
created_at DATETIME DEFAULT CURRENT_TIMESTAMP
```

#### `productos`
```sql
id_producto INTEGER PRIMARY KEY AUTOINCREMENT
nombre TEXT NOT NULL
precio REAL NOT NULL
stock INTEGER NOT NULL CHECK(stock >= 0)
created_at DATETIME DEFAULT CURRENT_TIMESTAMP
```

#### `metodos_pago`
```sql
id_metodo INTEGER PRIMARY KEY AUTOINCREMENT
nombre TEXT UNIQUE NOT NULL
descripcion TEXT
activo BOOLEAN DEFAULT 1
```

#### `ventas`
```sql
id_venta INTEGER PRIMARY KEY AUTOINCREMENT
id_cliente INTEGER NOT NULL (FK -> clientes)
fecha DATETIME DEFAULT CURRENT_TIMESTAMP
```

#### `detalle_venta`
```sql
id_detalle INTEGER PRIMARY KEY AUTOINCREMENT
id_venta INTEGER NOT NULL (FK -> ventas)
id_producto INTEGER NOT NULL (FK -> productos)
cantidad INTEGER NOT NULL CHECK(cantidad > 0)
subtotal REAL NOT NULL
```

#### `pagos`
```sql
id_pago INTEGER PRIMARY KEY AUTOINCREMENT
id_venta INTEGER NOT NULL (FK -> ventas)
id_metodo INTEGER NOT NULL (FK -> metodos_pago)
monto REAL NOT NULL CHECK(monto >= 0)
fecha DATETIME DEFAULT CURRENT_TIMESTAMP
```

### Índices

```sql
CREATE INDEX idx_cliente ON ventas(id_cliente)
CREATE INDEX idx_producto ON detalle_venta(id_producto)
CREATE INDEX idx_pago_metodo ON pagos(id_metodo)
CREATE INDEX idx_venta_detalle ON detalle_venta(id_venta)
CREATE INDEX idx_venta_pago ON pagos(id_venta)
```

### Vista

```sql
CREATE VIEW resumen_ventas AS
SELECT v.id_venta, c.nombre AS cliente, SUM(d.subtotal) AS total, v.fecha
FROM ventas v
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN detalle_venta d ON v.id_venta = d.id_venta
GROUP BY v.id_venta
```

## 📊 Reportes Disponibles

1. **Total Comprado por Cliente**: Monto total gastado por cada cliente
2. **Productos Más Vendidos**: Ranking de productos por cantidad vendida
3. **Clientes Sin Compras**: Identifica clientes potenciales
4. **Recaudación por Método de Pago**: Ingresos por cada forma de pago
5. **Resumen de Ventas**: Vista general de todas las ventas
6. **Productos Bajo Stock**: Alertas de reorden
7. **Top Clientes**: Clientes mejores por número de compras
8. **Estadísticas Generales**: Totales y promedios del sistema

## 🛠️ Características Técnicas Principales

### Transacciones ACID

Toda venta se crea en una transacción que:
1. Valida cliente y método de pago
2. Valida stock disponible de cada producto
3. Crea registro de venta
4. Inserta detalles de cada item
5. Actualiza stock de productos
6. Registra el pago
7. Si algo falla → ROLLBACK automático

Ejemplo de uso:
```python
exito, mensaje, id_venta = repo.crear_venta_transaccional(
    cliente_id=1,
    items=[
        {"id_producto": 5, "cantidad": 2},
        {"id_producto": 10, "cantidad": 1}
    ],
    metodo_pago_id=1
)
```

### Consultas Parametrizadas

Todas las consultas usan `?` para evitar SQL injection:

```python
cursor.execute("SELECT * FROM clientes WHERE nombre LIKE ?", (f"%{nombre}%",))
```

### Validación de Entradas

- Validación de números positivos
- Validación de emails únicos
- Validación de stock no negativo
- Manejo de excepciones integrado

## 📈 Análisis de Datos

### Con Pandas (Opcional)

Si instalas pandas:

```bash
pip install pandas
```

Puedes hacer análisis avanzado desde `analysis.py`:

```bash
python analysis.py
# Selecciona opción 2
```

Obtiene:
- Estadísticas de ventas
- Top clientes
- Tendencias

### CSV Estándar

Sin pandas, exporta a CSV usando bibliotecas estándar de Python:

```bash
python analysis.py
# Selecciona opción 1
```

Genera archivos:
- `reporte_resumen_ventas.csv`
- `reporte_total_por_cliente.csv`
- `reporte_productos_vendidos.csv`
- `reporte_clientes_sin_compras.csv`
- `reporte_recaudacion_por_metodo.csv`
- `reporte_bajo_stock.csv`
- `reporte_top_clientes.csv`

## 🔧 Uso Avanzado

### Limpiar Base de Datos

```python
import db
db.clear_database()  # Elimina datos (mantiene estructura)
```

### Ejecutar Consultas Personalizadas

```python
import db

# Consulta SELECT
resultados = db.execute_query("SELECT * FROM clientes WHERE ciudad = ?", ("Madrid",))

# INSERT/UPDATE/DELETE
afectadas = db.execute_update("UPDATE productos SET stock = stock + 10 WHERE id_producto = ?", (1,))

# Transacciones
operaciones = [
    ("INSERT INTO ...", (valores,)),
    ("UPDATE ...", (valores,))
]
exito, msg = db.execute_transaction(operaciones)
```

### Importar en Otros Proyectos

```python
import repositories as repo
import reports

# Crear cliente
cliente_id = repo.crear_cliente("Juan", "juan@email.com", "Madrid")

# Obtener reporte
datos = reports.reporte_total_por_cliente()
```

## 📋 Ejemplos de Ejecución

### Crear 200 Clientes, 500 Productos y 1500 Ventas

```bash
$ python seed.py --clientes 200 --productos 500 --ventas 1500

🌱 Iniciando siembra de datos...
  Limpiando base de datos...
  Creando 6 métodos de pago...
  Creando 200 clientes...
    ... 50/200
    ... 100/200
    ... 150/200
    ... 200/200
  ✓ 200 clientes creados
  ...
✅ Siembra completada!
   Clientes: 200
   Productos: 500
   Métodos de pago: 6
   Ventas: 1500
```

### Ver Reportes de Ventas

```bash
$ python app.py

[Selecciona: 5. Reportes → 5. Resumen de Ventas]

============================================================
  RESUMEN DE VENTAS
============================================================

ID     Cliente                        Total        Fecha
------ ------------------------------ ------------ -------------------
1001   Juan García                    $542.50      2026-03-02 14:30:00
1000   María López                    $1250.00     2026-03-02 14:29:15
999    Carlos Rodríguez              $875.25      2026-03-02 14:28:45
...
```

## ⚠️ Notas Importantes

1. **SQLite en Producción**: SQLite es ideal para aplicaciones pequeñas/medianas. Para 10,000+ usuarios concurrentes, migra a PostgreSQL o MySQL.

2. **Respaldos**: Haz backup periódico de `ventas.db`:
   ```bash
   cp ventas.db ventas.db.backup
   ```

3. **Corrupción de BD**: Si `ventas.db` se corrompe:
   ```bash
   rm ventas.db
   python db.py
   python seed.py --clientes 100 --productos 300 --ventas 500
   ```

4. **Compatibilidad**: Funciona en Windows, macOS y Linux.

## 🐛 Troubleshooting

### Error: "ImportError: No module named 'db'"

Asegúrate de ejecutar desde el directorio del proyecto:
```bash
cd centro_inventarios_ventas
python app.py
```

### Error: "database is locked"

SQLite bloquea cuando hay múltiples procesos. Soluciona con:
- Cierra todas las instancias de la app
- Espera unos segundos
- Reinicia

### Stock queda negativo

Actualiza a la última versión de `seed.py` que tiene mejor validación.

## 📝 Licencia

Código abierto para uso educativo y comercial.

## 👨‍💻 Autor

Desarrollado como sistema de gestión empresarial completo en Python.

---

**¡Disfruta tu sistema de inventario y ventas!** 🎉

Para más detalles técnicos, revisa los docstrings en cada archivo `.py`.
