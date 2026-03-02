"""
Módulo de repositorios.
Implementa CRUD y operaciones de negocio.
"""

from typing import List, Dict, Optional, Tuple
from datetime import datetime
import db


# ============ CLIENTES ============


def crear_cliente(nombre: str, correo: Optional[str] = None, ciudad: Optional[str] = None) -> int:
    """Crea un nuevo cliente. Retorna el ID del cliente creado."""
    query = """
        INSERT INTO clientes (nombre, correo, ciudad)
        VALUES (?, ?, ?)
    """
    return db.execute_insert(query, (nombre, correo, ciudad))


def listar_clientes() -> List[dict]:
    """Retorna todos los clientes."""
    query = "SELECT * FROM clientes ORDER BY id_cliente"
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def obtener_cliente(cliente_id: int) -> Optional[dict]:
    """Obtiene un cliente específico por ID."""
    query = "SELECT * FROM clientes WHERE id_cliente = ?"
    row = db.execute_query(query, (cliente_id,), fetch_one=True)
    return dict(row) if row else None


def buscar_clientes_por_nombre(nombre: str) -> List[dict]:
    """Busca clientes por nombre (búsqueda parcial)."""
    query = "SELECT * FROM clientes WHERE nombre LIKE ? ORDER BY nombre"
    rows = db.execute_query(query, (f"%{nombre}%",))
    return [dict(row) for row in rows]


def actualizar_cliente(cliente_id: int, nombre: Optional[str] = None, 
                      correo: Optional[str] = None, ciudad: Optional[str] = None) -> bool:
    """Actualiza datos de un cliente. Retorna True si se actualizó."""
    updates = []
    params = []
    
    if nombre is not None:
        updates.append("nombre = ?")
        params.append(nombre)
    if correo is not None:
        updates.append("correo = ?")
        params.append(correo)
    if ciudad is not None:
        updates.append("ciudad = ?")
        params.append(ciudad)
    
    if not updates:
        return False
    
    params.append(cliente_id)
    query = f"UPDATE clientes SET {', '.join(updates)} WHERE id_cliente = ?"
    
    return db.execute_update(query, tuple(params)) > 0


# ============ PRODUCTOS ============


def crear_producto(nombre: str, precio: float, stock: int) -> int:
    """Crea un nuevo producto. Retorna el ID del producto creado."""
    if precio < 0:
        raise ValueError("El precio no puede ser negativo")
    if stock < 0:
        raise ValueError("El stock no puede ser negativo")
    
    query = """
        INSERT INTO productos (nombre, precio, stock)
        VALUES (?, ?, ?)
    """
    return db.execute_insert(query, (nombre, precio, stock))


def listar_productos() -> List[dict]:
    """Retorna todos los productos."""
    query = "SELECT * FROM productos ORDER BY id_producto"
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def obtener_producto(producto_id: int) -> Optional[dict]:
    """Obtiene un producto específico por ID."""
    query = "SELECT * FROM productos WHERE id_producto = ?"
    row = db.execute_query(query, (producto_id,), fetch_one=True)
    return dict(row) if row else None


def buscar_productos_por_nombre(nombre: str) -> List[dict]:
    """Busca productos por nombre."""
    query = "SELECT * FROM productos WHERE nombre LIKE ? ORDER BY nombre"
    rows = db.execute_query(query, (f"%{nombre}%",))
    return [dict(row) for row in rows]


def actualizar_producto(producto_id: int, nombre: Optional[str] = None,
                       precio: Optional[float] = None, stock: Optional[int] = None) -> bool:
    """Actualiza datos de un producto."""
    updates = []
    params = []
    
    if nombre is not None:
        updates.append("nombre = ?")
        params.append(nombre)
    if precio is not None:
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        updates.append("precio = ?")
        params.append(precio)
    if stock is not None:
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        updates.append("stock = ?")
        params.append(stock)
    
    if not updates:
        return False
    
    params.append(producto_id)
    query = f"UPDATE productos SET {', '.join(updates)} WHERE id_producto = ?"
    
    return db.execute_update(query, tuple(params)) > 0


# ============ MÉTODOS DE PAGO ============


def crear_metodo_pago(nombre: str, descripcion: Optional[str] = None, activo: bool = True) -> int:
    """Crea un nuevo método de pago."""
    query = """
        INSERT INTO metodos_pago (nombre, descripcion, activo)
        VALUES (?, ?, ?)
    """
    return db.execute_insert(query, (nombre, descripcion, int(activo)))


def listar_metodos_pago(solo_activos: bool = False) -> List[dict]:
    """Retorna todos los métodos de pago."""
    if solo_activos:
        query = "SELECT * FROM metodos_pago WHERE activo = 1 ORDER BY nombre"
    else:
        query = "SELECT * FROM metodos_pago ORDER BY nombre"
    rows = db.execute_query(query)
    return [dict(row) for row in rows]


def obtener_metodo_pago(metodo_id: int) -> Optional[dict]:
    """Obtiene un método de pago específico."""
    query = "SELECT * FROM metodos_pago WHERE id_metodo = ?"
    row = db.execute_query(query, (metodo_id,), fetch_one=True)
    return dict(row) if row else None


def actualizar_metodo_pago(metodo_id: int, nombre: Optional[str] = None,
                          descripcion: Optional[str] = None, activo: Optional[bool] = None) -> bool:
    """Actualiza un método de pago."""
    updates = []
    params = []
    
    if nombre is not None:
        updates.append("nombre = ?")
        params.append(nombre)
    if descripcion is not None:
        updates.append("descripcion = ?")
        params.append(descripcion)
    if activo is not None:
        updates.append("activo = ?")
        params.append(int(activo))
    
    if not updates:
        return False
    
    params.append(metodo_id)
    query = f"UPDATE metodos_pago SET {', '.join(updates)} WHERE id_metodo = ?"
    
    return db.execute_update(query, tuple(params)) > 0


# ============ VENTAS ============


def crear_venta_transaccional(
    cliente_id: int,
    items: List[Dict[str, int]],  # [{"id_producto": X, "cantidad": Y}, ...]
    metodo_pago_id: int
) -> Tuple[bool, str, Optional[int]]:
    """
    Crea una venta completa en transacción.
    
    Args:
        cliente_id: ID del cliente
        items: Lista de dicts con id_producto y cantidad
        metodo_pago_id: ID del método de pago
    
    Returns:
        (éxito: bool, mensaje: str, id_venta: Optional[int])
    """
    # Validaciones iniciales
    cliente = obtener_cliente(cliente_id)
    if not cliente:
        return False, f"Cliente con ID {cliente_id} no existe", None
    
    metodo = obtener_metodo_pago(metodo_pago_id)
    if not metodo:
        return False, f"Método de pago con ID {metodo_pago_id} no existe", None
    
    if not metodo["activo"]:
        return False, f"Método de pago '{metodo['nombre']}' no está activo", None
    
    if not items:
        return False, "La venta debe contener al menos 1 producto", None
    
    # Validar stock y calcular total
    detalles_preparados = []
    total_venta = 0.0
    
    for item in items:
        producto_id = item.get("id_producto")
        cantidad = item.get("cantidad")
        
        if not producto_id or not cantidad or cantidad <= 0:
            return False, "Producto o cantidad inválidos", None
        
        producto = obtener_producto(producto_id)
        if not producto:
            return False, f"Producto con ID {producto_id} no existe", None
        
        if producto["stock"] < cantidad:
            return (
                False,
                f"Stock insuficiente: {producto['nombre']} "
                f"(disponible: {producto['stock']}, solicitado: {cantidad})",
                None
            )
        
        subtotal = producto["precio"] * cantidad
        detalles_preparados.append({
            "id_producto": producto_id,
            "cantidad": cantidad,
            "subtotal": subtotal
        })
        total_venta += subtotal
    
    # Construcción de operaciones transaccionales
    operations = []
    
    # 1. Insertar venta
    operations.append((
        "INSERT INTO ventas (id_cliente) VALUES (?)",
        (cliente_id,)
    ))
    
    # 2. Insertar detalles (se hace con cursor lastrowid después)
    # 3. Actualizar stock
    # 4. Insertar pago
    
    try:
        from sqlite3 import connect
        conn = connect(db.DB_NAME)
        conn.row_factory = conn.row_factory  # Mantener configuración
        cursor = conn.cursor()
        
        cursor.execute("BEGIN")
        
        # Insertar venta
        cursor.execute("INSERT INTO ventas (id_cliente) VALUES (?)", (cliente_id,))
        id_venta = cursor.lastrowid
        
        # Insertar detalles y reducir stock
        for detalle in detalles_preparados:
            cursor.execute(
                """INSERT INTO detalle_venta (id_venta, id_producto, cantidad, subtotal)
                   VALUES (?, ?, ?, ?)""",
                (id_venta, detalle["id_producto"], detalle["cantidad"], detalle["subtotal"])
            )
            
            cursor.execute(
                "UPDATE productos SET stock = stock - ? WHERE id_producto = ?",
                (detalle["cantidad"], detalle["id_producto"])
            )
        
        # Insertar pago
        cursor.execute(
            """INSERT INTO pagos (id_venta, id_metodo, monto)
               VALUES (?, ?, ?)""",
            (id_venta, metodo_pago_id, total_venta)
        )
        
        conn.commit()
        conn.close()
        
        return True, f"Venta {id_venta} registrada exitosamente", id_venta
    
    except Exception as e:
        return False, f"Error al crear venta: {str(e)}", None


def obtener_venta(venta_id: int) -> Optional[dict]:
    """Obtiene una venta específica con sus detalles."""
    query = """
        SELECT v.id_venta, v.id_cliente, c.nombre as cliente, v.fecha,
               SUM(d.subtotal) as total
        FROM ventas v
        JOIN clientes c ON v.id_cliente = c.id_cliente
        JOIN detalle_venta d ON v.id_venta = d.id_venta
        WHERE v.id_venta = ?
        GROUP BY v.id_venta
    """
    row = db.execute_query(query, (venta_id,), fetch_one=True)
    if not row:
        return None
    
    venta = dict(row)
    
    # Obtener detalles
    detalle_query = """
        SELECT d.id_detalle, p.nombre, d.cantidad, p.precio, d.subtotal
        FROM detalle_venta d
        JOIN productos p ON d.id_producto = p.id_producto
        WHERE d.id_venta = ?
    """
    detalles = db.execute_query(detalle_query, (venta_id,))
    venta["detalles"] = [dict(row) for row in detalles]
    
    # Obtener pago
    pago_query = """
        SELECT p.monto, m.nombre as metodo
        FROM pagos p
        JOIN metodos_pago m ON p.id_metodo = m.id_metodo
        WHERE p.id_venta = ?
    """
    pago = db.execute_query(pago_query, (venta_id,), fetch_one=True)
    venta["pago"] = dict(pago) if pago else None
    
    return venta


def listar_ventas(cliente_id: Optional[int] = None, limite: int = 50) -> List[dict]:
    """Retorna lista de ventas."""
    if cliente_id:
        query = """
            SELECT v.id_venta, c.nombre, SUM(d.subtotal) as total, v.fecha
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id_cliente
            JOIN detalle_venta d ON v.id_venta = d.id_venta
            WHERE v.id_cliente = ?
            GROUP BY v.id_venta
            ORDER BY v.fecha DESC
            LIMIT ?
        """
        rows = db.execute_query(query, (cliente_id, limite))
    else:
        query = """
            SELECT v.id_venta, c.nombre, SUM(d.subtotal) as total, v.fecha
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id_cliente
            JOIN detalle_venta d ON v.id_venta = d.id_venta
            GROUP BY v.id_venta
            ORDER BY v.fecha DESC
            LIMIT ?
        """
        rows = db.execute_query(query, (limite,))
    
    return [dict(row) for row in rows]
