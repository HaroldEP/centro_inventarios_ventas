"""
Aplicación principal de inventario y ventas.
Menú interactivo para gestionar clientes, productos, ventas y reportes.

Uso:
    python app.py
"""

import sys
from typing import Optional, List, Dict
import db
import repositories as repo
import reports
from analysis import mostrar_menu_analisis


def limpiar_pantalla():
    """Limpia la pantalla de la consola."""
    import os
    os.system("cls" if sys.platform == "win32" else "clear")


def pausa():
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input("\nPresiona Enter para continuar...")


def mostrar_encabezado(titulo: str):
    """Muestra un encabezado formateado."""
    print("\n" + "="*60)
    print(f"  {titulo.upper()}")
    print("="*60)


def validar_numero(prompt: str, minimo: int = 1) -> int:
    """Valida entrada numérica del usuario."""
    while True:
        try:
            valor = int(input(prompt))
            if valor >= minimo:
                return valor
            print(f"❌ Debes ingresar un número >= {minimo}")
        except ValueError:
            print("❌ Debes ingresar un número válido")


def validar_float(prompt: str, minimo: float = 0) -> float:
    """Valida entrada numérica decimal del usuario."""
    while True:
        try:
            valor = float(input(prompt))
            if valor >= minimo:
                return valor
            print(f"❌ Debes ingresar un número >= {minimo}")
        except ValueError:
            print("❌ Debes ingresar un número válido")


# ============ MENÚ CLIENTES ============


def menu_crear_cliente():
    """Menú para crear un nuevo cliente."""
    mostrar_encabezado("Crear Nuevo Cliente")
    
    nombre = input("Nombre del cliente: ").strip()
    if not nombre:
        print("❌ El nombre es obligatorio")
        return
    
    correo = input("Correo (opcional): ").strip() or None
    ciudad = input("Ciudad (opcional): ").strip() or None
    
    try:
        cliente_id = repo.crear_cliente(nombre, correo, ciudad)
        print(f"✓ Cliente creado exitosamente (ID: {cliente_id})")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def menu_listar_clientes():
    """Menú para listar clientes."""
    mostrar_encabezado("Listado de Clientes")
    
    clientes = repo.listar_clientes()
    
    if not clientes:
        print("No hay clientes registrados")
        return
    
    print(f"\nTotal: {len(clientes)} clientes\n")
    print(f"{'ID':<5} {'Nombre':<30} {'Correo':<30} {'Ciudad':<15}")
    print("-" * 80)
    
    for cliente in clientes[:50]:  # Mostrar máximo 50
        nombre = cliente['nombre'][:28]
        correo = cliente['correo'][:28] if cliente['correo'] else "-"
        ciudad = cliente['ciudad'][:13] if cliente['ciudad'] else "-"
        print(f"{cliente['id_cliente']:<5} {nombre:<30} {correo:<30} {ciudad:<15}")


def menu_buscar_cliente():
    """Menú para buscar clientes."""
    mostrar_encabezado("Buscar Clientes")
    
    nombre = input("Ingresa parte del nombre a buscar: ").strip()
    if not nombre:
        print("❌ Debes ingresar un nombre")
        return
    
    clientes = repo.buscar_clientes_por_nombre(nombre)
    
    if not clientes:
        print("❌ No se encontraron clientes")
        return
    
    print(f"\nResultados: {len(clientes)} cliente(s)\n")
    print(f"{'ID':<5} {'Nombre':<30} {'Correo':<30} {'Ciudad':<15}")
    print("-" * 80)
    
    for cliente in clientes:
        nombre_col = cliente['nombre'][:28]
        correo = cliente['correo'][:28] if cliente['correo'] else "-"
        ciudad = cliente['ciudad'][:13] if cliente['ciudad'] else "-"
        print(f"{cliente['id_cliente']:<5} {nombre_col:<30} {correo:<30} {ciudad:<15}")


def menu_editar_cliente():
    """Menú para editar un cliente."""
    mostrar_encabezado("Editar Cliente")
    
    cliente_id = validar_numero("ID del cliente: ")
    cliente = repo.obtener_cliente(cliente_id)
    
    if not cliente:
        print(f"❌ Cliente con ID {cliente_id} no encontrado")
        return
    
    print(f"\nCliente actual: {cliente['nombre']}")
    print("Deja en blanco para no cambiar un campo")
    
    nombre = input("Nuevo nombre: ").strip() or None
    correo = input("Nuevo correo: ").strip() or None
    ciudad = input("Nueva ciudad: ").strip() or None
    
    if repo.actualizar_cliente(cliente_id, nombre, correo, ciudad):
        print("✓ Cliente actualizado exitosamente")
    else:
        print("❌ No se realizaron cambios")


def menu_clientes():
    """Menú principal para gestión de clientes."""
    while True:
        mostrar_encabezado("Gestión de Clientes")
        print("1. Crear cliente")
        print("2. Listar clientes")
        print("3. Buscar cliente")
        print("4. Editar cliente")
        print("5. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            menu_crear_cliente()
            pausa()
        elif opcion == "2":
            menu_listar_clientes()
            pausa()
        elif opcion == "3":
            menu_buscar_cliente()
            pausa()
        elif opcion == "4":
            menu_editar_cliente()
            pausa()
        elif opcion == "5":
            break
        else:
            print("❌ Opción no válida")
            pausa()


# ============ MENÚ PRODUCTOS ============


def menu_crear_producto():
    """Menú para crear un nuevo producto."""
    mostrar_encabezado("Crear Nuevo Producto")
    
    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        print("❌ El nombre es obligatorio")
        return
    
    precio = validar_float("Precio: $")
    stock = validar_numero("Stock inicial: ", minimo=0)
    
    try:
        producto_id = repo.crear_producto(nombre, precio, stock)
        print(f"✓ Producto creado exitosamente (ID: {producto_id})")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def menu_listar_productos():
    """Menú para listar productos."""
    mostrar_encabezado("Listado de Productos")
    
    productos = repo.listar_productos()
    
    if not productos:
        print("No hay productos registrados")
        return
    
    print(f"\nTotal: {len(productos)} productos\n")
    print(f"{'ID':<5} {'Nombre':<35} {'Precio':<12} {'Stock':<8}")
    print("-" * 60)
    
    for producto in productos[:50]:
        nombre = producto['nombre'][:33]
        print(f"{producto['id_producto']:<5} {nombre:<35} ${producto['precio']:<11.2f} {producto['stock']:<8}")


def menu_buscar_producto():
    """Menú para buscar productos."""
    mostrar_encabezado("Buscar Productos")
    
    nombre = input("Ingresa parte del nombre a buscar: ").strip()
    if not nombre:
        print("❌ Debes ingresar un nombre")
        return
    
    productos = repo.buscar_productos_por_nombre(nombre)
    
    if not productos:
        print("❌ No se encontraron productos")
        return
    
    print(f"\nResultados: {len(productos)} producto(s)\n")
    print(f"{'ID':<5} {'Nombre':<35} {'Precio':<12} {'Stock':<8}")
    print("-" * 60)
    
    for producto in productos:
        nombre_col = producto['nombre'][:33]
        print(f"{producto['id_producto']:<5} {nombre_col:<35} ${producto['precio']:<11.2f} {producto['stock']:<8}")


def menu_editar_producto():
    """Menú para editar un producto."""
    mostrar_encabezado("Editar Producto")
    
    producto_id = validar_numero("ID del producto: ")
    producto = repo.obtener_producto(producto_id)
    
    if not producto:
        print(f"❌ Producto con ID {producto_id} no encontrado")
        return
    
    print(f"\nProducto actual: {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")
    print("Deja en blanco para no cambiar un campo")
    
    nombre = input("Nuevo nombre: ").strip() or None
    
    precio_input = input("Nuevo precio: ").strip()
    precio = float(precio_input) if precio_input else None
    
    stock_input = input("Nuevo stock: ").strip()
    stock = int(stock_input) if stock_input else None
    
    if repo.actualizar_producto(producto_id, nombre, precio, stock):
        print("✓ Producto actualizado exitosamente")
    else:
        print("❌ No se realizaron cambios")


def menu_productos():
    """Menú principal para gestión de productos."""
    while True:
        mostrar_encabezado("Gestión de Productos")
        print("1. Crear producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("4. Editar producto")
        print("5. Ver productos con bajo stock")
        print("6. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            menu_crear_producto()
            pausa()
        elif opcion == "2":
            menu_listar_productos()
            pausa()
        elif opcion == "3":
            menu_buscar_producto()
            pausa()
        elif opcion == "4":
            menu_editar_producto()
            pausa()
        elif opcion == "5":
            mostrar_encabezado("Productos con Bajo Stock")
            productos = reports.reporte_productos_bajo_stock(umbral=20)
            if productos:
                print(f"\n{'ID':<5} {'Nombre':<35} {'Stock':<8}")
                print("-" * 50)
                for p in productos:
                    nombre = p['nombre'][:33]
                    print(f"{p['id_producto']:<5} {nombre:<35} {p['stock']:<8}")
            else:
                print("No hay productos con bajo stock")
            pausa()
        elif opcion == "6":
            break
        else:
            print("❌ Opción no válida")
            pausa()


# ============ MENÚ MÉTODOS DE PAGO ============


def menu_metodos_pago():
    """Menú para gestión de métodos de pago."""
    while True:
        mostrar_encabezado("Gestión de Métodos de Pago")
        
        metodos = repo.listar_metodos_pago()
        
        print(f"\nMétodos de pago activos:\n")
        if metodos:
            print(f"{'ID':<5} {'Nombre':<30} {'Estado':<10}")
            print("-" * 45)
            for metodo in metodos:
                estado = "✓ Activo" if metodo['activo'] else "✗ Inactivo"
                print(f"{metodo['id_metodo']:<5} {metodo['nombre']:<30} {estado:<10}")
        
        print("\n1. Crear método de pago")
        print("2. Activar/Desactivar método")
        print("3. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            mostrar_encabezado("Crear Método de Pago")
            nombre = input("Nombre del método: ").strip()
            descripcion = input("Descripción (opcional): ").strip() or None
            
            try:
                metodo_id = repo.crear_metodo_pago(nombre, descripcion, activo=True)
                print(f"✓ Método creado exitosamente (ID: {metodo_id})")
            except Exception as e:
                print(f"❌ Error: {str(e)}")
            pausa()
        elif opcion == "2":
            metodo_id = validar_numero("ID del método a cambiar: ")
            metodo = repo.obtener_metodo_pago(metodo_id)
            
            if not metodo:
                print(f"❌ Método con ID {metodo_id} no encontrado")
            else:
                nuevo_estado = not metodo['activo']
                if repo.actualizar_metodo_pago(metodo_id, activo=nuevo_estado):
                    estado = "activado" if nuevo_estado else "desactivado"
                    print(f"✓ Método {estado} exitosamente")
                else:
                    print("❌ Error al actualizar")
            pausa()
        elif opcion == "3":
            break
        else:
            print("❌ Opción no válida")
            pausa()


# ============ MENÚ VENTAS ============


def menu_crear_venta():
    """Menú para crear una nueva venta."""
    mostrar_encabezado("Crear Nueva Venta")
    
    # Seleccionar cliente
    print("\n1. Seleccionar cliente existente")
    print("2. Buscar cliente por nombre")
    
    opcion_cliente = input("\nSelecciona una opción: ").strip()
    
    if opcion_cliente == "1":
        clientes = repo.listar_clientes()
        if not clientes:
            print("❌ No hay clientes registrados")
            return
        
        print(f"\n{'ID':<5} {'Nombre':<30}")
        print("-" * 35)
        for cliente in clientes[:20]:
            print(f"{cliente['id_cliente']:<5} {cliente['nombre']:<30}")
        
        cliente_id = validar_numero("\nID del cliente: ")
    elif opcion_cliente == "2":
        nombre_busqueda = input("Nombre a buscar: ").strip()
        clientes = repo.buscar_clientes_por_nombre(nombre_busqueda)
        
        if not clientes:
            print("❌ No se encontraron clientes")
            return
        
        print(f"\n{'ID':<5} {'Nombre':<30}")
        print("-" * 35)
        for cliente in clientes:
            print(f"{cliente['id_cliente']:<5} {cliente['nombre']:<30}")
        
        cliente_id = validar_numero("\nID del cliente: ")
    else:
        print("❌ Opción no válida")
        return
    
    cliente = repo.obtener_cliente(cliente_id)
    if not cliente:
        print(f"❌ Cliente con ID {cliente_id} no encontrado")
        return
    
    print(f"\n✓ Cliente seleccionado: {cliente['nombre']}")
    
    # Agregar productos
    items = []
    while True:
        print(f"\nProductos en la venta: {len(items)}")
        
        if items:
            total = sum(item.get("subtotal", 0) for item in items)
            print(f"Subtotal: ${total:.2f}")
        
        print("\n1. Agregar producto")
        print("2. Confirmar venta")
        print("3. Cancelar")
        
        opcion_item = input("\nSelecciona una opción: ").strip()
        
        if opcion_item == "1":
            # Buscar producto
            nombre_producto = input("Nombre del producto a buscar: ").strip()
            productos = repo.buscar_productos_por_nombre(nombre_producto)
            
            if not productos:
                print("❌ No se encontraron productos")
                continue
            
            print(f"\n{'ID':<5} {'Nombre':<35} {'Precio':<12} {'Stock':<8}")
            print("-" * 60)
            for producto in productos[:10]:
                nombre = producto['nombre'][:33]
                print(f"{producto['id_producto']:<5} {nombre:<35} ${producto['precio']:<11.2f} {producto['stock']:<8}")
            
            producto_id = validar_numero("\nID del producto: ")
            producto = repo.obtener_producto(producto_id)
            
            if not producto:
                print(f"❌ Producto con ID {producto_id} no encontrado")
                continue
            
            print(f"\n✓ Producto: {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")
            cantidad = validar_numero("Cantidad: ", minimo=1)
            
            if cantidad > producto['stock']:
                print(f"❌ Stock insuficiente (disponible: {producto['stock']})")
                continue
            
            subtotal = producto['precio'] * cantidad
            items.append({
                "id_producto": producto_id,
                "cantidad": cantidad,
                "subtotal": subtotal
            })
            print(f"✓ Producto agregado (Subtotal: ${subtotal:.2f})")
        
        elif opcion_item == "2":
            if not items:
                print("❌ Debes agregar al menos un producto")
                continue
            
            # Seleccionar método de pago
            metodos = repo.listar_metodos_pago(solo_activos=True)
            
            if not metodos:
                print("❌ No hay métodos de pago activos")
                continue
            
            print(f"\n{'ID':<5} {'Nombre':<30}")
            print("-" * 35)
            for metodo in metodos:
                print(f"{metodo['id_metodo']:<5} {metodo['nombre']:<30}")
            
            metodo_pago_id = validar_numero("\nID del método de pago: ")
            
            # Crear venta
            exito, mensaje, id_venta = repo.crear_venta_transaccional(
                cliente_id, items, metodo_pago_id
            )
            
            if exito:
                total = sum(item["subtotal"] for item in items)
                print(f"\n✓ ¡Venta registrada exitosamente!")
                print(f"  ID de venta: {id_venta}")
                print(f"  Total: ${total:.2f}")
            else:
                print(f"\n❌ Error: {mensaje}")
            
            break
        
        elif opcion_item == "3":
            print("❌ Venta cancelada")
            break
        else:
            print("❌ Opción no válida")


def menu_ventas():
    """Menú principal para gestión de ventas."""
    while True:
        mostrar_encabezado("Gestión de Ventas")
        print("1. Crear nueva venta")
        print("2. Ver últimas ventas")
        print("3. Ver detalles de una venta")
        print("4. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            menu_crear_venta()
            pausa()
        elif opcion == "2":
            mostrar_encabezado("Últimas Ventas")
            ventas = repo.listar_ventas(limite=20)
            
            if ventas:
                print(f"\n{'ID':<6} {'Cliente':<30} {'Total':<12} {'Fecha':<19}")
                print("-" * 67)
                for venta in ventas:
                    cliente_col = venta['nombre'][:28]
                    print(f"{venta['id_venta']:<6} {cliente_col:<30} ${venta['total']:<11.2f} {str(venta['fecha']):<19}")
            else:
                print("No hay ventas registradas")
            pausa()
        elif opcion == "3":
            venta_id = validar_numero("ID de la venta: ")
            venta = repo.obtener_venta(venta_id)
            
            if not venta:
                print(f"❌ Venta con ID {venta_id} no encontrada")
            else:
                mostrar_encabezado(f"Venta #{venta['id_venta']}")
                print(f"\nCliente: {venta['cliente']}")
                print(f"Fecha: {venta['fecha']}")
                print(f"Total: ${venta['total']:.2f}")
                
                print("\nDetalles:")
                print(f"{'Producto':<35} {'Cantidad':<10} {'Unitario':<12} {'Subtotal':<12}")
                print("-" * 69)
                for detalle in venta['detalles']:
                    nombre = detalle['nombre'][:33]
                    print(f"{nombre:<35} {detalle['cantidad']:<10} ${detalle['precio']:<11.2f} ${detalle['subtotal']:<11.2f}")
                
                if venta['pago']:
                    print(f"\nMétodo de pago: {venta['pago']['metodo']}")
                    print(f"Monto pagado: ${venta['pago']['monto']:.2f}")
            pausa()
        elif opcion == "4":
            break
        else:
            print("❌ Opción no válida")
            pausa()


# ============ MENÚ REPORTES ============


def menu_reportes():
    """Menú principal para reportes."""
    while True:
        mostrar_encabezado("Reportes")
        print("1. Total comprado por cliente")
        print("2. Productos más vendidos")
        print("3. Clientes sin compras")
        print("4. Recaudación por método de pago")
        print("5. Resumen de ventas (vista)")
        print("6. Estadísticas generales")
        print("7. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            mostrar_encabezado("Total Comprado por Cliente")
            datos = reports.reporte_total_por_cliente()
            
            if datos:
                print(f"\n{'ID':<5} {'Nombre':<25} {'Ciudad':<15} {'Compras':<8} {'Total':<12}")
                print("-" * 65)
                for row in datos[:30]:
                    nombre = row['nombre'][:23]
                    ciudad = row['ciudad'][:13] if row['ciudad'] else "No spec."
                    print(f"{row['id_cliente']:<5} {nombre:<25} {ciudad:<15} {row['num_compras']:<8} ${row['total_comprado']:<11.2f}")
            else:
                print("No hay datos disponibles")
            pausa()
        
        elif opcion == "2":
            mostrar_encabezado("Productos Más Vendidos")
            datos = reports.reporte_productos_mas_vendidos(limite=30)
            
            if datos:
                print(f"\n{'ID':<5} {'Nombre':<35} {'Cantidad':<10} {'Ingresos':<12}")
                print("-" * 62)
                for row in datos:
                    nombre = row['nombre'][:33]
                    print(f"{row['id_producto']:<5} {nombre:<35} {row['cantidad_vendida']:<10} ${row['ingresos_totales']:<11.2f}")
            else:
                print("No hay datos disponibles")
            pausa()
        
        elif opcion == "3":
            mostrar_encabezado("Clientes Sin Compras")
            datos = reports.reporte_clientes_sin_compras()
            
            if datos:
                print(f"\n{'ID':<5} {'Nombre':<30} {'Correo':<30}")
                print("-" * 65)
                for row in datos:
                    nombre = row['nombre'][:28]
                    correo = row['correo'][:28] if row['correo'] else "-"
                    print(f"{row['id_cliente']:<5} {nombre:<30} {correo:<30}")
            else:
                print("✓ Todos los clientes han realizado compras!")
            pausa()
        
        elif opcion == "4":
            mostrar_encabezado("Recaudación por Método de Pago")
            datos = reports.reporte_recaudacion_por_metodo_pago()
            
            if datos:
                print(f"\n{'Método':<30} {'Pagos':<8} {'Total Recaudado':<15}")
                print("-" * 53)
                for row in datos:
                    print(f"{row['nombre']:<30} {row['num_pagos']:<8} ${row['total_recaudado']:<14.2f}")
            else:
                print("No hay datos disponibles")
            pausa()
        
        elif opcion == "5":
            mostrar_encabezado("Resumen de Ventas")
            datos = reports.reporte_resumen_ventas_vista()
            
            if datos:
                print(f"\n{'ID':<6} {'Cliente':<30} {'Total':<12} {'Fecha':<19}")
                print("-" * 67)
                for row in datos:
                    cliente_col = row['cliente'][:28]
                    print(f"{row['id_venta']:<6} {cliente_col:<30} ${row['total']:<11.2f} {str(row['fecha']):<19}")
            else:
                print("No hay ventas registradas")
            pausa()
        
        elif opcion == "6":
            mostrar_encabezado("Estadísticas Generales")
            stats = reports.reporte_estadisticas_generales()
            
            print(f"\n   Total de clientes: {stats.get('total_clientes', 0)}")
            print(f"   Total de productos: {stats.get('total_productos', 0)}")
            print(f"   Total de ventas: {stats.get('total_ventas', 0)}")
            print(f"   Ingresos totales: ${stats.get('ingresos_totales', 0):.2f}")
            print(f"   Cantidad de items vendidos: {stats.get('cantidad_items_vendidos', 0)}")
            print(f"   Stock total disponible: {stats.get('stock_total', 0)} unidades")
            print(f"   Promedio de gasto por cliente: ${stats.get('promedio_gasto_cliente', 0):.2f}")
            pausa()
        
        elif opcion == "7":
            break
        else:
            print("❌ Opción no válida")
            pausa()


# ============ MENÚ PRINCIPAL ============


def menu_principal():
    """Menú principal de la aplicación."""
    # Inicializar BD
    db.init_database()
    
    while True:
        limpiar_pantalla()
        print("\n" + "="*60)
        print("   🏪 SISTEMA DE INVENTARIO Y VENTAS")
        print("="*60)
        print("\n1. Gestión de Clientes")
        print("2. Gestión de Productos")
        print("3. Gestión de Métodos de Pago")
        print("4. Crear Venta")
        print("5. Reportes")
        print("6. Análisis y Exportación")
        print("7. Salir")
        print("="*60)
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            menu_clientes()
        elif opcion == "2":
            menu_productos()
        elif opcion == "3":
            menu_metodos_pago()
        elif opcion == "4":
            menu_crear_venta()
            pausa()
        elif opcion == "5":
            menu_reportes()
        elif opcion == "6":
            mostrar_menu_analisis()
        elif opcion == "7":
            print("\n👋 ¡Hasta luego!")
            sys.exit(0)
        else:
            print("❌ Opción no válida")
            pausa()


if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        sys.exit(1)
