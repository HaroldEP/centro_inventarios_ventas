"""
Generador de datos masivos para la base de datos.
Crea clientes, productos, métodos de pago y ventas aleatorias.

Uso:
    python seed.py --clientes 200 --productos 500 --ventas 1500
    python seed.py  # Usa valores por defecto
"""

import sys
import random
from typing import List
import repositories as repo
import db

# Listas de datos realistas
NOMBRES_CLIENTES = [
    "Juan García", "María López", "Carlos Rodríguez", "Ana Martínez",
    "Pedro Hernández", "Laura Fernández", "José Luis Sánchez", "Isabel Torres",
    "Antonio Jiménez", "Francisca Díaz", "Miguel Ángel Costa", "Rosa María López",
    "David Ramírez", "Carmen González", "Javier Martínez", "Julio Iglesias",
    "Fernando Ruiz", "Diana Vargas", "Esteban Flores", "Beatriz Silva",
    "Ricardo Mendoza", "Valentina Bravo", "Alfonso Huerta", "Margarita Reyes",
]

CIUDADES = [
    "Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Palma",
    "Las Palmas", "Murcia", "Córdoba", "Valladolid", "Zaragoza", "Gijón",
    "Hospitalet", "A Coruña", "Vitoria", "Guadalajara", "Salamanca", "Almería",
]

NOMBRES_PRODUCTOS = [
    "Laptop", "Monitor", "Teclado", "Ratón", "Webcam", "Auriculares",
    "Micrófono", "Memoria USB", "SSD 256GB", "SSD 512GB", "RAM 8GB", "RAM 16GB",
    "Procesador Intel i5", "Procesador AMD Ryzen 5", "Placa Base",
    "Fuente 650W", "Fuente 850W", "Carcasa PC", "Ventilador CPU",
    "Pasta térmica", "Cable HDMI", "Cable USB-C", "Docking Station",
    "Hub USB", "Adaptador VGA", "Pantalla Tablet", "Funda Laptop",
    "Soporte Monitor", "Almohadilla Mouse", "Escritorio Gamer",
    "Silla Gamer", "Lámpara LED", "Cargador Universal", "Power Bank",
    "Router WiFi 6", "Cable Ethernet", "Switch Ethernet", "Camera IP",
    "Impresora Láser", "Escáner A4", "Ráfaga de Tinta",
]

METODOS_PAGO_INICIALES = [
    ("Tarjeta Crédito", "Visa, Mastercard, American Express"),
    ("Tarjeta Débito", "Débito bancario directo"),
    ("Transferencia Bancaria", "Transferencia a cuenta bancaria"),
    ("Efectivo", "Pago en efectivo"),
    ("Cheque", "Pago con cheque"),
    ("PayPal", "Pago digital a través de PayPal"),
]


def generar_email(nombre: str) -> str:
    """Genera un email a partir del nombre."""
    dominios = ["gmail.com", "yahoo.com", "outlook.com", "empresa.com", "correo.es"]
    partes = nombre.lower().replace(" ", ".")
    return f"{partes}@{random.choice(dominios)}"


def seed_database(num_clientes: int = 100, num_productos: int = 300, num_ventas: int = 500):
    """
    Siembra la base de datos con datos aleatorios.
    
    Args:
        num_clientes: Número de clientes a crear
        num_productos: Número de productos a crear
        num_ventas: Número de ventas a crear
    """
    print("🌱 Iniciando siembra de datos...")
    
    # Limpiar BD
    print("  Limpiando base de datos...")
    db.clear_database()
    
    # 1. Crear métodos de pago
    print(f"  Creando {len(METODOS_PAGO_INICIALES)} métodos de pago...")
    metodos_pago_ids = []
    for nombre, descripcion in METODOS_PAGO_INICIALES:
        mid = repo.crear_metodo_pago(nombre, descripcion, activo=True)
        metodos_pago_ids.append(mid)
    
    # 2. Crear clientes
    print(f"  Creando {num_clientes} clientes...")
    cliente_ids = []
    for i in range(num_clientes):
        nombre = random.choice(NOMBRES_CLIENTES) + f" {i+1}"
        correo = generar_email(nombre)
        ciudad = random.choice(CIUDADES)
        try:
            cid = repo.crear_cliente(nombre, correo, ciudad)
            cliente_ids.append(cid)
        except:
            # Ignorar duplicados de email
            pass
        
        if (i + 1) % 50 == 0:
            print(f"    ... {i+1}/{num_clientes}")
    
    cliente_ids = cliente_ids[:num_clientes]
    print(f"  ✓ {len(cliente_ids)} clientes creados")
    
    # 3. Crear productos
    print(f"  Creando {num_productos} productos...")
    producto_ids = []
    for i in range(num_productos):
        nombre = random.choice(NOMBRES_PRODUCTOS) + f" v{random.randint(1, 5)}"
        precio = round(random.uniform(10, 2000), 2)
        stock = random.randint(10, 500)
        try:
            pid = repo.crear_producto(nombre, precio, stock)
            producto_ids.append(pid)
        except:
            pass
        
        if (i + 1) % 100 == 0:
            print(f"    ... {i+1}/{num_productos}")
    
    producto_ids = producto_ids[:num_productos]
    print(f"  ✓ {len(producto_ids)} productos creados")
    
    # 4. Crear ventas
    print(f"  Creando {num_ventas} ventas...")
    ventas_exitosas = 0
    intentos = 0
    
    while ventas_exitosas < num_ventas and intentos < num_ventas * 2:
        intentos += 1
        
        cliente_id = random.choice(cliente_ids)
        metodo_pago_id = random.choice(metodos_pago_ids)
        
        # Generar items de 1 a 5 productos
        num_items = random.randint(1, 5)
        items = []
        
        for _ in range(num_items):
            producto_id = random.choice(producto_ids)
            cantidad = random.randint(1, 10)
            
            # Validar stock disponible
            producto = repo.obtener_producto(producto_id)
            if producto and producto["stock"] >= cantidad:
                items.append({
                    "id_producto": producto_id,
                    "cantidad": cantidad
                })
        
        # Solo crear venta si hay items válidos
        if items:
            exito, mensaje, id_venta = repo.crear_venta_transaccional(
                cliente_id, items, metodo_pago_id
            )
            
            if exito:
                ventas_exitosas += 1
                if (ventas_exitosas) % 100 == 0:
                    print(f"    ... {ventas_exitosas}/{num_ventas}")
    
    print(f"  ✓ {ventas_exitosas} ventas creadas")
    
    # Resumen
    print("\n✅ Siembra completada!")
    print(f"   Clientes: {len(cliente_ids)}")
    print(f"   Productos: {len(producto_ids)}")
    print(f"   Métodos de pago: {len(metodos_pago_ids)}")
    print(f"   Ventas: {ventas_exitosas}")


def parse_args():
    """Parsea argumentos de línea de comandos."""
    args = {
        "clientes": 100,
        "productos": 300,
        "ventas": 500,
    }
    
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == "--clientes" and i + 1 < len(sys.argv):
            args["clientes"] = int(sys.argv[i + 1])
            i += 2
        elif sys.argv[i] == "--productos" and i + 1 < len(sys.argv):
            args["productos"] = int(sys.argv[i + 1])
            i += 2
        elif sys.argv[i] == "--ventas" and i + 1 < len(sys.argv):
            args["ventas"] = int(sys.argv[i + 1])
            i += 2
        else:
            i += 1
    
    return args


if __name__ == "__main__":
    # Inicializar BD
    db.init_database()
    
    # Parsear argumentos
    args = parse_args()
    
    # Sembrar datos
    seed_database(
        num_clientes=args["clientes"],
        num_productos=args["productos"],
        num_ventas=args["ventas"]
    )
