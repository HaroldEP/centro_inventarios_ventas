"""
Script de prueba rápida para validar que el proyecto funciona correctamente.

Uso:
    python test.py
"""

import db
import repositories as repo
import reports
import sys


def test_database_creation():
    """Test 1: Crear base de datos y tablas."""
    print("✓ Test 1: Crear base de datos y tablas...")
    try:
        db.init_database()
        print("  ✓ Base de datos inicializada correctamente")
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_crud_clientes():
    """Test 2: CRUD de clientes."""
    print("\n✓ Test 2: CRUD de clientes...")
    try:
        # Crear
        cliente_id = repo.crear_cliente("Juan Pérez", "juan@email.com", "Madrid")
        print(f"  ✓ Cliente creado: ID {cliente_id}")
        
        # Obtener
        cliente = repo.obtener_cliente(cliente_id)
        assert cliente['nombre'] == "Juan Pérez"
        print(f"  ✓ Cliente obtenido: {cliente['nombre']}")
        
        # Actualizar
        ok = repo.actualizar_cliente(cliente_id, nombre="Juan Carlos Pérez")
        assert ok
        print("  ✓ Cliente actualizado")
        
        # Listar
        clientes = repo.listar_clientes()
        assert len(clientes) > 0
        print(f"  ✓ Total de clientes: {len(clientes)}")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_crud_productos():
    """Test 3: CRUD de productos."""
    print("\n✓ Test 3: CRUD de productos...")
    try:
        # Crear
        producto_id = repo.crear_producto("Laptop", 999.99, 10)
        print(f"  ✓ Producto creado: ID {producto_id}")
        
        # Obtener
        producto = repo.obtener_producto(producto_id)
        assert producto['nombre'] == "Laptop"
        assert producto['stock'] == 10
        print(f"  ✓ Producto obtenido: {producto['nombre']} (${producto['precio']:.2f})")
        
        # Actualizar
        ok = repo.actualizar_producto(producto_id, precio=1099.99)
        assert ok
        print("  ✓ Precio actualizado")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_metodos_pago():
    """Test 4: Métodos de pago."""
    print("\n✓ Test 4: Métodos de pago...")
    try:
        # Crear
        metodo_id = repo.crear_metodo_pago("Tarjeta Crédito", "Visa/MC/Amex")
        print(f"  ✓ Método de pago creado: ID {metodo_id}")
        
        # Obtener
        metodo = repo.obtener_metodo_pago(metodo_id)
        assert metodo['nombre'] == "Tarjeta Crédito"
        print(f"  ✓ Método obtenido: {metodo['nombre']}")
        
        # Listar
        metodos = repo.listar_metodos_pago(solo_activos=True)
        assert len(metodos) > 0
        print(f"  ✓ Total de métodos activos: {len(metodos)}")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_venta_transaccional():
    """Test 5: Crear venta transaccional."""
    print("\n✓ Test 5: Crear venta con transacción...")
    try:
        # Preparar datos
        cliente_id = repo.crear_cliente("María García", "maria@email.com", "Barcelona")
        producto_id = repo.crear_producto("Monitor", 250.00, 5)
        metodo_id = repo.crear_metodo_pago("Transferencia", "Transferencia bancaria")
        
        # Crear venta
        items = [
            {"id_producto": producto_id, "cantidad": 2}
        ]
        
        exito, mensaje, id_venta = repo.crear_venta_transaccional(
            cliente_id, items, metodo_id
        )
        
        assert exito
        assert id_venta is not None
        print(f"  ✓ Venta creada: ID {id_venta}")
        
        # Validar stock actualizado
        producto = repo.obtener_producto(producto_id)
        assert producto['stock'] == 3  # 5 - 2
        print(f"  ✓ Stock actualizado correctamente: {producto['stock']}")
        
        # Obtener venta
        venta = repo.obtener_venta(id_venta)
        assert venta['cliente'] == "María García"
        print(f"  ✓ Venta obtenida: {venta['cliente']} - ${venta['total']:.2f}")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_reportes():
    """Test 6: Reportes."""
    print("\n✓ Test 6: Generar reportes...")
    try:
        # Crear más ventas para tener datos
        cliente_id = repo.crear_cliente("Carlos López", "carlos@email.com", "Valencia")
        producto_id = repo.crear_producto("Teclado", 75.00, 20)
        metodo_id = repo.crear_metodo_pago("Efectivo", "Pago en efectivo")
        
        items = [
            {"id_producto": producto_id, "cantidad": 3}
        ]
        repo.crear_venta_transaccional(cliente_id, items, metodo_id)
        
        # Ejecutar reportes
        
        # Reporte 1: Total por cliente
        datos = reports.reporte_total_por_cliente()
        assert len(datos) > 0
        print(f"  ✓ Reporte total por cliente: {len(datos)} registros")
        
        # Reporte 2: Productos vendidos
        datos = reports.reporte_productos_mas_vendidos()
        assert len(datos) > 0
        print(f"  ✓ Reporte productos más vendidos: {len(datos)} registros")
        
        # Reporte 3: Clientes sin compras
        datos = reports.reporte_clientes_sin_compras()
        print(f"  ✓ Reporte clientes sin compras: {len(datos)} registros")
        
        # Reporte 4: Recaudación por método
        datos = reports.reporte_recaudacion_por_metodo_pago()
        assert len(datos) > 0
        print(f"  ✓ Reporte recaudación por método: {len(datos)} registros")
        
        # Reporte 5: Resumen de ventas
        datos = reports.reporte_resumen_ventas_vista()
        assert len(datos) > 0
        print(f"  ✓ Reporte resumen de ventas: {len(datos)} registros")
        
        # Reporte 6: Estadísticas generales
        stats = reports.reporte_estadisticas_generales()
        print(f"  ✓ Estadísticas generales:")
        print(f"    - Clientes: {stats.get('total_clientes', 0)}")
        print(f"    - Productos: {stats.get('total_productos', 0)}")
        print(f"    - Ventas: {stats.get('total_ventas', 0)}")
        print(f"    - Ingresos: ${stats.get('ingresos_totales', 0):.2f}")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_validaciones():
    """Test 7: Validaciones y manejo de errores."""
    print("\n✓ Test 7: Validaciones...")
    try:
        # Precio negativo
        try:
            repo.crear_producto("Producto Inválido", -10, 5)
            print("  ✗ Debería rechazar precio negativo")
            return False
        except ValueError:
            print("  ✓ Rechaza precio negativo")
        
        # Stock negativo
        try:
            repo.crear_producto("Producto Inválido", 10, -5)
            print("  ✗ Debería rechazar stock negativo")
            return False
        except ValueError:
            print("  ✓ Rechaza stock negativo")
        
        # Venta con stock insuficiente
        cliente = repo.crear_cliente("Test", "test@test.com")
        producto = repo.crear_producto("Test Prod", 100, 1)
        metodo = repo.crear_metodo_pago("Test Pago", "Test")
        
        exito, _, _ = repo.crear_venta_transaccional(
            cliente,
            [{"id_producto": producto, "cantidad": 100}],
            metodo
        )
        
        if exito:
            print("  ✗ Debería rechazar venta con stock insuficiente")
            return False
        else:
            print("  ✓ Rechaza venta con stock insuficiente")
        
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def main():
    """Ejecuta todos los tests."""
    print("="*60)
    print("   PRUEBAS DEL SISTEMA DE INVENTARIO Y VENTAS")
    print("="*60)
    
    
    # Inicializar BD
    db.init_database()
    db.clear_database()
    tests = [
        test_database_creation,
        test_crud_clientes,
        test_crud_productos,
        test_metodos_pago,
        test_venta_transaccional,
        test_reportes,
        test_validaciones,
    ]
    
    resultados = []
    for test in tests:
        try:
            resultado = test()
            resultados.append(resultado)
        except Exception as e:
            print(f"\n✗ Error no controlado: {e}")
            resultados.append(False)
    
    # Resumen
    print("\n" + "="*60)
    print(f"RESULTADOS: {sum(resultados)}/{len(resultados)} pruebas pasadas")
    print("="*60)
    
    if all(resultados):
        print("\n✅ ¡TODAS LAS PRUEBAS PASARON CORRECTAMENTE!")
        return 0
    else:
        print("\n❌ Algunas pruebas fallaron. Revisa los errores arriba.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
