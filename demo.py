"""
Script de demostración rápida.
Muestra ejemplos de uso del sistema sin interfaz interactiva.

Uso:
    python demo.py
"""

import db
import repositories as repo
import reports


def print_section(titulo):
    """Imprime un título de sección."""
    print(f"\n{'='*70}")
    print(f"  {titulo.upper()}")
    print('='*70)


def demo():
    """Ejecuta demostración."""
    db.init_database()
    
    print_section("Demostración del Sistema de Inventario y Ventas")
    
    # 1. Crear clientes
    print("\n1️⃣  CREANDO CLIENTES...")
    cliente1_id = repo.crear_cliente("Ana García", "ana@email.com", "Madrid")
    cliente2_id = repo.crear_cliente("Luis Martínez", "luis@email.com", "Barcelona")
    cliente3_id = repo.crear_cliente("Sofia López", "sofia@email.com", "Valencia")
    print(f"   ✓ 3 clientes creados (IDs: {cliente1_id}, {cliente2_id}, {cliente3_id})")
    
    # 2. Crear productos
    print("\n2️⃣  CREANDO PRODUCTOS...")
    laptops_id = repo.crear_producto("Laptop Dell XPS 13", 1299.99, 10)
    monitor_id = repo.crear_producto("Monitor LG 27\" 4K", 399.99, 15)
    teclado_id = repo.crear_producto("Teclado Mecánico", 129.99, 25)
    raton_id = repo.crear_producto("Ratón Inalámbrico", 49.99, 50)
    print(f"   ✓ 4 productos creados")
    print(f"     - Laptop: ${repo.obtener_producto(laptops_id)['precio']:.2f} (Stock: 10)")
    print(f"     - Monitor: ${repo.obtener_producto(monitor_id)['precio']:.2f} (Stock: 15)")
    print(f"     - Teclado: ${repo.obtener_producto(teclado_id)['precio']:.2f} (Stock: 25)")
    print(f"     - Ratón: ${repo.obtener_producto(raton_id)['precio']:.2f} (Stock: 50)")
    
    # 3. Crear métodos de pago
    print("\n3️⃣  CREANDO MÉTODOS DE PAGO...")
    tarjeta_id = repo.crear_metodo_pago("Tarjeta Crédito", "Visa, Mastercard, Amex")
    transferencia_id = repo.crear_metodo_pago("Transferencia", "Transferencia bancaria")
    print(f"   ✓ 2 métodos de pago creados")
    
    # 4. Crear ventas
    print("\n4️⃣  CREANDO VENTAS...")
    
    # Venta 1: Ana compra una laptop y un monitor
    exito1, msg1, venta1_id = repo.crear_venta_transaccional(
        cliente1_id,
        [
            {"id_producto": laptops_id, "cantidad": 1},
            {"id_producto": monitor_id, "cantidad": 1}
        ],
        tarjeta_id
    )
    print(f"   ✓ Venta #{venta1_id} - {msg1.split('(')[0].strip()}")
    
    # Venta 2: Luis compra 2 teclados y un ratón
    exito2, msg2, venta2_id = repo.crear_venta_transaccional(
        cliente2_id,
        [
            {"id_producto": teclado_id, "cantidad": 2},
            {"id_producto": raton_id, "cantidad": 1}
        ],
        transferencia_id
    )
    print(f"   ✓ Venta #{venta2_id} - {msg2.split('(')[0].strip()}")
    
    # Venta 3: Sofia compra un monitor
    exito3, msg3, venta3_id = repo.crear_venta_transaccional(
        cliente3_id,
        [
            {"id_producto": monitor_id, "cantidad": 1}
        ],
        tarjeta_id
    )
    print(f"   ✓ Venta #{venta3_id} - {msg3.split('(')[0].strip()}")
    
    # 5. Mostrar detalle de una venta
    print("\n5️⃣  DETALLES DE VENTA...")
    venta = repo.obtener_venta(venta1_id)
    print(f"\n   Venta #{venta['id_venta']} - Cliente: {venta['cliente']}")
    print(f"   Fecha: {venta['fecha']}")
    print(f"\n   {'Producto':<35} {'Cantidad':<10} {'Precio':<12} {'Subtotal':<12}")
    print("   " + "-"*69)
    for detalle in venta['detalles']:
        nombre = detalle['nombre'][:33]
        print(f"   {nombre:<35} {detalle['cantidad']:<10} ${detalle['precio']:<11.2f} ${detalle['subtotal']:<11.2f}")
    print(f"\n   {'TOTAL':<35} {'':<10} {'':<12} ${venta['total']:<11.2f}")
    if venta['pago']:
        print(f"   Método de pago: {venta['pago']['metodo']}")
    
    # 6. Mostrar stock actualizado
    print("\n6️⃣  INVENTARIO ACTUALIZADO...")
    print(f"\n   ID  Producto              Stock")
    print("   " + "-"*40)
    for p in [laptops_id, monitor_id, teclado_id, raton_id]:
        producto = repo.obtener_producto(p)
        nombre = producto['nombre'][:25]
        print(f"   {p:<3} {nombre:<25} {producto['stock']:<5}")
    
    # 7. Reportes
    print("\n7️⃣  REPORTES...")
    
    # Total por cliente
    print("\n   📊 Total Comprado por Cliente:")
    datos = reports.reporte_total_por_cliente()
    print(f"   {'Cliente':<30} {'Compras':<10} {'Total':<12}")
    print("   " + "-"*52)
    for row in datos:
        cliente_col = row['nombre'][:28]
        print(f"   {cliente_col:<30} {row['num_compras']:<10} ${row['total_comprado']:<11.2f}")
    
    # Productos más vendidos
    print("\n   📊 Productos Más Vendidos:")
    datos = reports.reporte_productos_mas_vendidos()
    if datos:
        print(f"   {'Producto':<35} {'Cantidad':<10} {'Ingresos':<12}")
        print("   " + "-"*57)
        for row in datos:
            nombre = row['nombre'][:33]
            print(f"   {nombre:<35} {row['cantidad_vendida']:<10} ${row['ingresos_totales']:<11.2f}")
    
    # Recaudación por método
    print("\n   📊 Recaudación por Método de Pago:")
    datos = reports.reporte_recaudacion_por_metodo_pago()
    print(f"   {'Método':<30} {'Pagos':<10} {'Total':<12}")
    print("   " + "-"*52)
    for row in datos:
        print(f"   {row['nombre']:<30} {row['num_pagos']:<10} ${row['total_recaudado']:<11.2f}")
    
    # Estadísticas generales
    print("\n   📊 Estadísticas Generales:")
    stats = reports.reporte_estadisticas_generales()
    print(f"   • Total de clientes: {stats['total_clientes']}")
    print(f"   • Total de productos: {stats['total_productos']}")
    print(f"   • Total de ventas: {stats['total_ventas']}")
    print(f"   • Ingresos totales: ${stats['ingresos_totales']:.2f}")
    print(f"   • Promedio de gasto por cliente: ${stats['promedio_gasto_cliente']:.2f}")
    
    # 8. Exportar CSV
    print("\n8️⃣  EXPORTANDO A CSV...")
    if reports.exportar_resumen_a_csv("resumen_demo.csv"):
        print("   ✓ Resumen de ventas exportado a: resumen_demo.csv")
    
    print("\n" + "="*70)
    print("✅ DEMOSTRACIÓN COMPLETADA")
    print("="*70)
    print("\n📖 Para más detalles, ejecuta: python app.py")
    print("📊 Para generar muchos datos: python seed.py --clientes 500 --productos 1000 --ventas 2000\n")


if __name__ == "__main__":
    # Limpiar BD antes de demostración
    db.clear_database()
    demo()
