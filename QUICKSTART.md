# 🚀 Inicio Rápido

## 60 segundos para empezar

### Opción 1: Script Automático (Recomendado)

**Linux/Mac:**
```bash
bash setup.sh
```

**Windows:**
```cmd
setup.bat
```

### Opción 2: Manual Step-by-Step

#### 1️⃣ Crear Base de Datos

```bash
python3 db.py
```

#### 2️⃣ Generar Datos de Prueba

```bash
# 50 clientes, 100 productos, 200 ventas
python3 seed.py --clientes 50 --productos 100 --ventas 200

# Más datos para pruebas grandes
python3 seed.py --clientes 500 --productos 1000 --ventas 2000
```

#### 3️⃣ Ejecutar Tests

```bash
python3 test.py
```

#### 4️⃣ Ver Demostración

```bash
python3 demo.py
```

#### 5️⃣ Iniciar Aplicación

```bash
python3 app.py
```

---

## Estructura de Menú

```
SISTEMA DE INVENTARIO Y VENTAS
├── 1. Gestión de Clientes
│   ├── Crear
│   ├── Listar
│   ├── Buscar
│   └── Editar
├── 2. Gestión de Productos
│   ├── Crear
│   ├── Listar
│   ├── Buscar
│   ├── Editar
│   └── Ver bajo stock
├── 3. Métodos de Pago
│   ├── Crear
│   └── Activar/Desactivar
├── 4. Crear Venta
│   ├── Seleccionar cliente
│   ├── Agregar productos
│   ├── Confirmar pago
│   └── Registrar transacción
├── 5. Reportes
│   ├── Total por cliente
│   ├── Productos vendidos
│   ├── Clientes sin compras
│   ├── Recaudación por método
│   ├── Resumen de ventas
│   └── Estadísticas generales
├── 6. Análisis y Exportación
│   ├── Exportar reportes (CSV)
│   ├── Análisis con Pandas
│   └── Generar CSVs individuales
└── 7. Salir
```

---

## Archivos Principales

| Archivo | Descripción |
|---------|-------------|
| `app.py` | Aplicación CLI con menú interactivo |
| `db.py` | Gestión de base de datos SQLite |
| `repositories.py` | CRUD y lógica de negocio |
| `reports.py` | Reportes SQL |
| `seed.py` | Generador de datos masivos |
| `analysis.py` | Exportación a CSV y análisis |
| `test.py` | Suite de pruebas |
| `demo.py` | Demostración completa |
| `ventas.db` | Base de datos SQLite (se crea al ejecutar) |

---

## Casos de Uso Comunes

### Crear una Venta Completa

```python
import db
import repositories as repo

db.init_database()

# 1. Crear cliente
cliente_id = repo.crear_cliente("Juan", "juan@email.com", "Madrid")

# 2. Crear producto
producto_id = repo.crear_producto("Laptop", 999.99, 10)

# 3. Crear método de pago
metodo_id = repo.crear_metodo_pago("Tarjeta Crédito")

# 4. Crear venta completa
exito, msg, venta_id = repo.crear_venta_transaccional(
    cliente_id=cliente_id,
    items=[{"id_producto": producto_id, "cantidad": 2}],
    metodo_pago_id=metodo_id
)

if exito:
    print(f"✓ Venta #{venta_id} creada")
```

### Generar Reporte

```python
import reports

# Total gastado por cliente
datos = reports.reporte_total_por_cliente()
for row in datos:
    print(f"{row['nombre']}: ${row['total_comprado']:.2f}")

# Exportar a CSV
reports.exportar_resumen_a_csv("mis_ventas.csv")
```

### Buscar y Actualizar

```python
import repositories as repo

# Buscar cliente
clientes = repo.buscar_clientes_por_nombre("Juan")

# Actualizar datos
repo.actualizar_cliente(clientes[0]['id_cliente'], ciudad="Barcelona")

print("✓ Cliente actualizado")
```

---

## Requisitos

- **Python 3.11+** (viene con SQLite3)
- **Linux, macOS o Windows**
- **(Opcional) pandas**: Para análisis avanzado `pip install pandas`
- **(Opcional) faker**: Para generar datos más reales `pip install faker`

---

## Troubleshooting

### "Module not found"
Asegúrate de ejecutar desde el directorio del proyecto:
```bash
cd centro_inventarios_ventas
python3 app.py
```

### "Database is locked"
SQLite se bloquea con múltiples accesos simultáneos. Solución:
1. Cierra todas las instancias de la app
2. Espera 5 segundos
3. Reinicia

### "No such table"
La BD no está creada. Ejecuta:
```bash
python3 db.py
```

---

## Datos de Ejemplo Predefinidos

Al ejecutar `seed.py`, se crean automáticamente:

**Clientes**: Nombres realistas de personas españolas

**Productos**: Equipos de computación
- Laptops, Monitores, Teclados, Mouses, etc.
- Precios variados de $10 a $2000

**Métodos de Pago** (6 opciones):
- Tarjeta Crédito
- Tarjeta Débito
- Transferencia Bancaria
- Efectivo
- Cheque
- PayPal

**Ciudades**: Madrid, Barcelona, Valencia, Sevilla, etc.

---

## Próximos Pasos

1. ✅ Ejecuta `python3 db.py` para crear BD
2. ✅ Ejecuta `python3 seed.py` para datos de prueba
3. ✅ Ejecuta `python3 app.py` para usar la aplicación
4. 📊 Genera reportes desde el menú (Opción 5)
5. 📤 Exporta a CSV desde análisis (Opción 6)

---

## Para Más Información

- 📖 **README.md** - Documentación completa
- 📚 **EXAMPLES.md** - 50+ ejemplos de código
- 🧪 **test.py** - Ejecutar pruebas
- 🎬 **demo.py** - Ver demostración en vivo

---

**¡Ya estás listo para usar el Sistema de Inventario y Ventas!** 🎉
