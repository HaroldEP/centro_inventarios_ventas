"""
Módulo de reportes.
Contiene consultas SQL para análisis de datos.
"""

from typing import List, Dict
import db


def reporte_total_por_cliente() -> List[dict]:
    """Retorna el total comprado por cada cliente."""
    query = """
        SELECT 
            c.id_cliente,
            c.nombre,
            c.ciudad,
            COUNT(v.id_venta) as num_compras,
            COALESCE(SUM(d.subtotal), 0) as total_comprado
        FROM clientes c
        LEFT JOIN ventas v ON c.id_cliente = v.id_cliente
        LEFT JOIN detalle_venta d ON v.id_venta = d.id_venta
        GROUP BY c.id_cliente
        ORDER BY total_comprado DESC
    """
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def reporte_productos_mas_vendidos(limite: int = 20) -> List[dict]:
    """Retorna los productos más vendidos."""
    query = """
        SELECT 
            p.id_producto,
            p.nombre,
            p.precio,
            SUM(d.cantidad) as cantidad_vendida,
            SUM(d.subtotal) as ingresos_totales,
            p.stock as stock_actual
        FROM productos p
        JOIN detalle_venta d ON p.id_producto = d.id_producto
        GROUP BY p.id_producto
        ORDER BY cantidad_vendida DESC
        LIMIT ?
    """
    rows = db.execute_query(query, (limite,))
    return [dict(row) for row in rows]


def reporte_clientes_sin_compras() -> List[dict]:
    """Retorna clientes que no han realizado compras."""
    query = """
        SELECT 
            c.id_cliente,
            c.nombre,
            c.correo,
            c.ciudad
        FROM clientes c
        LEFT JOIN ventas v ON c.id_cliente = v.id_cliente
        WHERE v.id_venta IS NULL
        ORDER BY c.nombre
    """
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def reporte_recaudacion_por_metodo_pago() -> List[dict]:
    """Retorna el total recaudado por cada método de pago."""
    query = """
        SELECT 
            m.id_metodo,
            m.nombre,
            m.descripcion,
            m.activo,
            COUNT(p.id_pago) as num_pagos,
            COALESCE(SUM(p.monto), 0) as total_recaudado
        FROM metodos_pago m
        LEFT JOIN pagos p ON m.id_metodo = p.id_metodo
        GROUP BY m.id_metodo
        ORDER BY total_recaudado DESC
    """
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def reporte_resumen_ventas_vista() -> List[dict]:
    """Retorna el resumen de ventas desde la vista resumen_ventas."""
    query = "SELECT * FROM resumen_ventas ORDER BY fecha DESC LIMIT 50"
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def reporte_productos_bajo_stock(umbral: int = 10) -> List[dict]:
    """Retorna productos con stock bajo."""
    query = """
        SELECT 
            id_producto,
            nombre,
            precio,
            stock
        FROM productos
        WHERE stock <= ?
        ORDER BY stock ASC
    """
    rows = db.execute_query(query, (umbral,))
    return [dict(row) for row in rows]


def reporte_estadisticas_generales() -> dict:
    """Retorna estadísticas generales del sistema."""
    queries = {
        "total_clientes": "SELECT COUNT(*) as cantidad FROM clientes",
        "total_productos": "SELECT COUNT(*) as cantidad FROM productos",
        "total_ventas": "SELECT COUNT(*) as cantidad FROM ventas",
        "ingresos_totales": "SELECT COALESCE(SUM(monto), 0) as total FROM pagos",
        "cantidad_items_vendidos": "SELECT COALESCE(SUM(cantidad), 0) as total FROM detalle_venta",
        "stock_total": "SELECT COALESCE(SUM(stock), 0) as total FROM productos",
        "promedio_gasto_cliente": """
            SELECT COALESCE(AVG(total_gasto), 0) as promedio
            FROM (
                SELECT SUM(d.subtotal) as total_gasto
                FROM ventas v
                JOIN detalle_venta d ON v.id_venta = d.id_venta
                GROUP BY v.id_cliente
            ) subquery
        """
    }
    
    resultado = {}
    for clave, query in queries.items():
        row = db.execute_query(query, fetch_one=True)
        if row:
    
               # Convertir sqlite3.Row a dict y obtener el primer valor
               row_dict = dict(row) if hasattr(row, '__iter__') else row
               valor = list(row_dict.values())[0] if isinstance(row_dict, dict) else row[0]
               resultado[clave] = valor
    return resultado


def reporte_ventas_por_fecha(fecha_inicio: str = None, fecha_fin: str = None) -> List[dict]:
    """
    Retorna ventas en un rango de fechas.
    
    Args:
        fecha_inicio: Formato YYYY-MM-DD
        fecha_fin: Formato YYYY-MM-DD
    """
    if fecha_inicio and fecha_fin:
        query = """
            SELECT 
                v.id_venta,
                c.nombre,
                SUM(d.subtotal) as total,
                v.fecha
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id_cliente
            JOIN detalle_venta d ON v.id_venta = d.id_venta
            WHERE DATE(v.fecha) >= ? AND DATE(v.fecha) <= ?
            GROUP BY v.id_venta
            ORDER BY v.fecha DESC
        """
        rows = db.execute_query(query, (fecha_inicio, fecha_fin))
    else:
        query = """
            SELECT 
                v.id_venta,
                c.nombre,
                SUM(d.subtotal) as total,
                v.fecha
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id_cliente
            JOIN detalle_venta d ON v.id_venta = d.id_venta
            GROUP BY v.id_venta
            ORDER BY v.fecha DESC
        """
        rows = db.execute_query(query)
    
    return [dict(row) for row in rows]


def reporte_top_clientes_por_compras(limite: int = 10) -> List[dict]:
    """Retorna los clientes con mayor cantidad de compras."""
    query = """
        SELECT 
            c.id_cliente,
            c.nombre,
            c.ciudad,
            COUNT(v.id_venta) as num_compras,
            SUM(d.subtotal) as total_gastado
        FROM clientes c
        JOIN ventas v ON c.id_cliente = v.id_cliente
        JOIN detalle_venta d ON v.id_venta = d.id_venta
        GROUP BY c.id_cliente
        ORDER BY num_compras DESC
        LIMIT ?
    """
    rows = db.execute_query(query, (limite,))
    return [dict(row) for row in rows]


def exportar_resumen_a_csv(nombre_archivo: str = "resumen_ventas.csv") -> bool:
    """
    Exporta el resumen de ventas a un archivo CSV.
    
    Args:
        nombre_archivo: Nombre del archivo a crear
    
    Returns:
        True si fue exitoso, False en caso contrario
    """
    import csv
    
    try:
        datos = reporte_resumen_ventas_vista()
        
        if not datos:
            return False
        
        # Obtener las claves de la primer fila
        claves = list(datos[0].keys())
        
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=claves)
            writer.writeheader()
            writer.writerows(datos)
        
        return True
    except Exception:
        return False


if __name__ == "__main__":
    # Prueba de reportes
    print("=== Total por Cliente ===")
    for row in reporte_total_por_cliente()[:3]:
        print(row)
