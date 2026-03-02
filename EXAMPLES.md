# 📚 Ejemplos de Uso

Ejemplos de cómo usar el sistema de inventario y ventas de forma programática.

## Tabla de Contenidos

1. [Conexión a la BD](#conexión-a-la-bd)
2. [CRUD de Clientes](#crud-de-clientes)
3. [CRUD de Productos](#crud-de-productos)
4. [Crear Ventas](#crear-ventas)
5. [Generar Reportes](#generar-reportes)
6. [Análisis Avanzado](#análisis-avanzado)

---

## Conexión a la BD

### Inicializar BD

```python
import db

# Crear tablas si no existen
db.init_database()
print("✓ Base de datos lista")
```

### Ejecutar Consultas Personalizadas

```python
import db

# SELECT
clientes = db.execute_query("SELECT * FROM clientes WHERE ciudad = ?", ("Madrid",))
for cliente in clientes:
    print(f"{cliente['nombre']} - {cliente['correo']}")

# INSERT
cliente_id = db.execute_insert(
    "INSERT INTO clientes (nombre, correo) VALUES (?, ?)",
    ("Juan", "juan@email.com")
)
print(f"Cliente creado con ID: {cliente_id}")

# UPDATE
filas_afectadas = db.execute_update(
    "UPDATE clientes SET ciudad = ? WHERE id_cliente = ?",
    ("Barcelona", 1)
)
print(f"Clientes actualizados: {filas_afectadas}")
```

### Transacciones

```python
import db

operations = [
    ("INSERT INTO clientes (nombre) VALUES (?)", ("Cliente A",)),
    ("UPDATE productos SET stock = stock + 10 WHERE id_producto = 1", ()),
]

exito, mensaje = db.execute_transaction(operations)
if exito:
    print("Transacción completada: " + mensaje)
else:
    print("Error: " + mensaje)
```

---

## CRUD de Clientes

### Crear Cliente

```python
import repositories as repo

cliente_id = repo.crear_cliente(
    nombre="María García",
    correo="maria@email.com",
    ciudad="Madrid"
)
print(f"Cliente creado: {cliente_id}")
```

### Obtener Cliente

```python
import repositories as repo

cliente = repo.obtener_cliente(1)
if cliente:
    print(f"{cliente['nombre']} ({cliente['ciudad']})")
    print(f"Email: {cliente['correo']}")
else:
    print("Cliente no encontrado")
```

### Listar Clientes

```python
import repositories as repo

clientes = repo.listar_clientes()
for cliente in clientes:
    print(f"• {cliente['nombre']} ({cliente['ciudad']})")
```

### Buscar Clientes

```python
import repositories as repo

# Búsqueda parcial por nombre
clientes = repo.buscar_clientes_por_nombre("María")
for cliente in clientes:
    print(f"• {cliente['nombre']}")
```

### Actualizar Cliente

```python
import repositories as repo

# Actualizar solo el campo que desees
exito = repo.actualizar_cliente(
    cliente_id=1,
    nombre="María García Ruiz",
    ciudad="Barcelona"
)

if exito:
    print("✓ Cliente actualizado")
else:
    print("❌ Sin cambios")
```

---

## CRUD de Productos

### Crear Producto

```python
import repositories as repo

producto_id = repo.crear_producto(
    nombre="Laptop Dell XPS 13",
    precio=1299.99,
    stock=10
)
print(f"Producto creado: {producto_id}")
```

### Obtener Producto

```python
import repositories as repo

producto = repo.obtener_producto(5)
if producto:
    print(f"{producto['nombre']} - ${producto['precio']:.2f}")
    print(f"Stock disponible: {producto['stock']}")
```

### Listar Productos

```python
import repositories as repo

# Todos los productos
productos = repo.listar_productos()

# Iterar y mostrar
for p in productos[:10]:  # Primeros 10
    print(f"• {p['nombre']}: ${p['precio']:.2f} (Stock: {p['stock']})")
```

### Búsqueda de Productos

```python
import repositories as repo

# Buscar por nombre
productos = repo.buscar_productos_por_nombre("Laptop")
for p in productos:
    print(f"• {p['nombre']} - ${p['precio']:.2f}")
```

### Actualizar Producto

```python
import repositories as repo

# Actualizar precio
exito = repo.actualizar_producto(
    producto_id=5,
    precio=999.99
)

# Actualizar stock
exito = repo.actualizar_producto(
    producto_id=5,
    stock=15
)
```

### Productos con Bajo Stock

```python
import reports

# Productos con menos de 10 unidades
bajos = reports.reporte_productos_bajo_stock(umbral=10)

for p in bajos:
    print(f"⚠️  {p['nombre']}: {p['stock']} unidades")
```

---

## Crear Ventas

### Crear Venta Simple

```python
import repositories as repo

# Datos necesarios
cliente_id = 1
items = [
    {"id_producto": 5, "cantidad": 2},
    {"id_producto": 10, "cantidad": 1},
]
metodo_pago_id = 1

# Crear venta
exito, mensaje, id_venta = repo.crear_venta_transaccional(
    cliente_id,
    items,
    metodo_pago_id
)

if exito:
    print(f"✓ Venta #{id_venta} creada exitosamente")
else:
    print(f"❌ Error: {mensaje}")
```

### Validar Stock Antes de Venta

```python
import repositories as repo

def crear_venta_segura(cliente_id, items, metodo_pago_id):
    """Crear venta validando stock disponible."""
    
    # Validar cada producto
    for item in items:
        producto = repo.obtener_producto(item["id_producto"])
        if not producto:
            return False, "Producto no existe"
        if producto["stock"] < item["cantidad"]:
            return False, f"Stock insuficiente: {producto['nombre']}"
    
    # Si todo está bien, crear venta
    return repo.crear_venta_transaccional(cliente_id, items, metodo_pago_id)

# Usar
exito, msg, venta_id = crear_venta_segura(1, [{"id_producto": 5, "cantidad": 2}], 1)
```

### Obtener Detalles de Venta

```python
import repositories as repo

venta = repo.obtener_venta(venta_id=1)

if venta:
    print(f"Venta: {venta['id_venta']}")
    print(f"Cliente: {venta['cliente']}")
    print(f"Total: ${venta['total']:.2f}")
    
    print("\nItems:")
    for detalle in venta['detalles']:
        print(f"  • {detalle['nombre']}: {detalle['cantidad']} x ${detalle['precio']:.2f}")
    
    if venta['pago']:
        print(f"\nMétodo de pago: {venta['pago']['metodo']}")
```

### Listar Ventas

```python
import repositories as repo

# Últimas 20 ventas
ventas = repo.listar_ventas(limite=20)

for venta in ventas:
    print(f"• Venta #{venta['id_venta']}: {venta['nombre']} - ${venta['total']:.2f}")

# Ventas de un cliente específico
ventas_cliente = repo.listar_ventas(cliente_id=1, limite=10)
```

---

## Generar Reportes

### Total Comprado por Cliente

```python
import reports

datos = reports.reporte_total_por_cliente()

print(f"{'Cliente':<30} {'Compras':<10} {'Total':<12}")
print("-" * 52)

for row in datos:
    print(f"{row['nombre']:<30} {row['num_compras']:<10} ${row['total_comprado']:<11.2f}")
```

### Productos Más Vendidos

```python
import reports

# Top 20 productos
datos = reports.reporte_productos_mas_vendidos(limite=20)

print(f"{'Producto':<35} {'Cantidad':<10} {'Ingresos':<12}")
print("-" * 57)

for row in datos:
    print(f"{row['nombre']:<35} {row['cantidad_vendida']:<10} ${row['ingresos_totales']:<11.2f}")
```

### Clientes Sin Compras

```python
import reports

datos = reports.reporte_clientes_sin_compras()

if datos:
    print(f"Clientes sin compras: {len(datos)}\n")
    for row in datos:
        print(f"• {row['nombre']} ({row['ciudad']})")
else:
    print("✓ Todos los clientes han realizado compras")
```

### Recaudación por Método de Pago

```python
import reports

datos = reports.reporte_recaudacion_por_metodo_pago()

print(f"{'Método':<30} {'Pagos':<10} {'Total':<15}")
print("-" * 55)

for row in datos:
    print(f"{row['nombre']:<30} {row['num_pagos']:<10} ${row['total_recaudado']:<14.2f}")
```

### Estadísticas Generales

```python
import reports

stats = reports.reporte_estadisticas_generales()

print(f"Estadísticas del Sistema")
print(f"{'='*40}")
print(f"Clientes: {stats['total_clientes']}")
print(f"Productos: {stats['total_productos']}")
print(f"Ventas: {stats['total_ventas']}")
print(f"Ingresos totales: ${stats['ingresos_totales']:.2f}")
print(f"Items vendidos: {stats['cantidad_items_vendidos']}")
print(f"Stock disponible: {stats['stock_total']} unidades")
print(f"Gasto promedio/cliente: ${stats['promedio_gasto_cliente']:.2f}")
```

### Resumen de Ventas (Vista SQL)

```python
import reports

datos = reports.reporte_resumen_ventas_vista()

for row in datos[:10]:
    print(f"Venta #{row['id_venta']}: {row['cliente']} - ${row['total']:.2f}")
```

---

## Análisis Avanzado

### Exportar a CSV

```python
import reports
import analysis

# Exportar resumen de ventas
exito = reports.exportar_resumen_a_csv("ventas.csv")
if exito:
    print("✓ CSV exportado: ventas.csv")

# Exportar todos los reportes
analysis.exportar_todos_los_reportes(directorio="./reportes")
```

### Con Pandas (Análisis)

```python
import pandas as pd
import reports

# Obtener datos
datos = reports.reporte_total_por_cliente()

# Crear DataFrame
df = pd.DataFrame(datos)

# Estadísticas
print(f"Total de clientes: {len(df)}")
print(f"Gasto promedio: ${df['total_comprado'].mean():.2f}")
print(f"Gasto máximo: ${df['total_comprado'].max():.2f}")

# Top 5 clientes
print("\nTop 5 Clientes:")
print(df.nlargest(5, 'total_comprado')[['nombre', 'total_comprado']])
```

### Filtrar y Transformar Datos

```python
import reports
import pandas as pd

# Obtener datos
datos = reports.reporte_productos_mas_vendidos()
df = pd.DataFrame(datos)

# Filtrar productos con ingresos > $1000
top_ingresos = df[df['ingresos_totales'] > 1000]

# Ordenar por cantidad vendida
ordenado = df.sort_values('cantidad_vendida', ascending=False)

# Exportar
ordenado.to_csv('productos_top.csv', index=False)
```

---

## Generador de Datos (Seed)

### Usar Seed Programáticamente

```python
import seed
import db

# Inicializar BD
db.init_database()

# Generar datos
seed.seed_database(
    num_clientes=200,
    num_productos=500,
    num_ventas=1500
)
```

### Personalizar Generación

```python
import db
import repositories as repo
import random

db.init_database()
db.clear_database()

# Crear clientes con datos específicos
clientes_datos = [
    ("Cliente A", "a@email.com", "Madrid"),
    ("Cliente B", "b@email.com", "Barcelona"),
    ("Cliente C", "c@email.com", "Valencia"),
]

for nombre, correo, ciudad in clientes_datos:
    repo.crear_cliente(nombre, correo, ciudad)

# Crear productos
productos = [
    ("Laptop", 999.99, 10),
    ("Monitor", 299.99, 20),
    ("Teclado", 79.99, 50),
]

for nombre, precio, stock in productos:
    repo.crear_producto(nombre, precio, stock)

print("✓ Datos personalizados creados")
```

---

## Manejo de Errores

### Excepciones Comunes

```python
import repositories as repo
import sqlite3

try:
    # Precio negativo
    repo.crear_producto("Producto", -10, 5)
except ValueError as e:
    print(f"❌ Error de validación: {e}")

try:
    # Crear venta con cliente inexistente
    exito, msg, vid = repo.crear_venta_transaccional(
        cliente_id=99999,
        items=[{"id_producto": 1, "cantidad": 1}],
        metodo_pago_id=1
    )
    if not exito:
        print(f"Venta no creada: {msg}")
except Exception as e:
    print(f"❌ Error: {e}")

try:
    # Email duplicado
    repo.crear_cliente("Cliente", "duplicado@email.com", "Madrid")
    repo.crear_cliente("Otro", "duplicado@email.com", "Barcelona")
except sqlite3.IntegrityError:
    print("❌ Email ya existe")
```

---

## Tips y Mejores Prácticas

1. **Siempre valida clientes y métodos existe antes de crear ventas**
2. **Usa transacciones para operaciones múltiples**
3. **Convierte `sqlite3.Row` a dict con `dict(row)`**
4. **Consultas parametrizadas para evitar SQL injection**
5. **Maneja excepciones de integridad (`IntegrityError`)**
6. **Haz backup periódico de `ventas.db`**
7. **Usa indexes para consultas donde filtra información**

---

## Consultas SQL Útiles

```python
import db

# Productos sin ventas
sin_ventas = db.execute_query("""
    SELECT p.id_producto, p.nombre
    FROM productos p
    LEFT JOIN detalle_venta d ON p.id_producto = d.id_producto
    WHERE d.id_detalle IS NULL
""")

# Clientes por número de compras
clientes_frecuentes = db.execute_query("""
    SELECT c.nombre, COUNT(v.id_venta) as compras
    FROM clientes c
    JOIN ventas v ON c.id_cliente = v.id_cliente
    GROUP BY c.id_cliente
    ORDER BY compras DESC
""")

# Ingresos por mes
ingresos_mes = db.execute_query("""
    SELECT strftime('%Y-%m', p.fecha) as mes, SUM(p.monto) as total
    FROM pagos p
    GROUP BY strftime('%Y-%m', p.fecha)
    ORDER BY mes DESC
""")
```

---

**¡Disfruta desarrollando con el Sistema de Inventario y Ventas!** 🎉
