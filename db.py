"""
Módulo de gestión de base de datos SQLite.
Maneja conexiones, creación de tablas, índices y vistas.
"""

import sqlite3
import os
from pathlib import Path
from typing import Optional, List, Tuple, Any

DB_NAME = "ventas.db"
DB_PATH = Path(DB_NAME)


def get_connection() -> sqlite3.Connection:
    """Obtiene una conexión a la base de datos."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Permite acceder a columnas por nombre
    return conn


def init_database() -> None:
    """Inicializa la base de datos creando tablas, índices y vistas si no existen."""
    with get_connection() as conn:
        cursor = conn.cursor()

        # Crear tabla clientes
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                correo TEXT UNIQUE,
                ciudad TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Crear tabla productos
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL,
                stock INTEGER NOT NULL CHECK(stock >= 0),
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Crear tabla métodos de pago
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS metodos_pago (
                id_metodo INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE NOT NULL,
                descripcion TEXT,
                activo BOOLEAN DEFAULT 1,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Crear tabla ventas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ventas (
                id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
                    ON DELETE RESTRICT ON UPDATE CASCADE
            )
        """)

        # Crear tabla detalle_venta
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS detalle_venta (
                id_detalle INTEGER PRIMARY KEY AUTOINCREMENT,
                id_venta INTEGER NOT NULL,
                id_producto INTEGER NOT NULL,
                cantidad INTEGER NOT NULL CHECK(cantidad > 0),
                subtotal REAL NOT NULL,
                FOREIGN KEY (id_venta) REFERENCES ventas(id_venta)
                    ON DELETE CASCADE ON UPDATE CASCADE,
                FOREIGN KEY (id_producto) REFERENCES productos(id_producto)
                    ON DELETE RESTRICT ON UPDATE CASCADE
            )
        """)

        # Crear tabla pagos
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pagos (
                id_pago INTEGER PRIMARY KEY AUTOINCREMENT,
                id_venta INTEGER NOT NULL,
                id_metodo INTEGER NOT NULL,
                monto REAL NOT NULL CHECK(monto >= 0),
                fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_venta) REFERENCES ventas(id_venta)
                    ON DELETE CASCADE ON UPDATE CASCADE,
                FOREIGN KEY (id_metodo) REFERENCES metodos_pago(id_metodo)
                    ON DELETE RESTRICT ON UPDATE CASCADE
            )
        """)

        # Crear índices para optimización
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_cliente ON ventas(id_cliente)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_producto ON detalle_venta(id_producto)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_pago_metodo ON pagos(id_metodo)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_venta_detalle ON detalle_venta(id_venta)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_venta_pago ON pagos(id_venta)"
        )

        # Crear vista resumen_ventas
        cursor.execute("""
            CREATE VIEW IF NOT EXISTS resumen_ventas AS
            SELECT 
                v.id_venta,
                c.nombre AS cliente,
                SUM(d.subtotal) AS total,
                v.fecha
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id_cliente
            JOIN detalle_venta d ON v.id_venta = d.id_venta
            GROUP BY v.id_venta
        """)

        conn.commit()


def execute_query(
    query: str, params: Tuple = (), fetch_one: bool = False
) -> Any:
    """
    Ejecuta una consulta SELECT.
    
    Args:
        query: Consulta SQL
        params: Parámetros para la consulta (para evitar SQL injection)
        fetch_one: Si True, retorna una fila; si False, retorna todas
    
    Returns:
        Una fila, lista de filas o None
    """
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        if fetch_one:
            return cursor.fetchone()
        return cursor.fetchall()


def execute_insert(query: str, params: Tuple = ()) -> int:
    """
    Ejecuta un INSERT y retorna el ID del registro creado.
    
    Args:
        query: Consulta SQL
        params: Parámetros para la consulta
    
    Returns:
        ID del registro insertado
    """
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor.lastrowid


def execute_update(query: str, params: Tuple = ()) -> int:
    """
    Ejecuta un UPDATE o DELETE.
    
    Args:
        query: Consulta SQL
        params: Parámetros para la consulta
    
    Returns:
        Número de filas afectadas
    """
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor.rowcount


def execute_transaction(
    operations: List[Tuple[str, Tuple]]
) -> Tuple[bool, str]:
    """
    Ejecuta múltiples operaciones en una transacción.
    
    Args:
        operations: Lista de tuplas (query, params)
    
    Returns:
        (éxito: bool, mensaje: str)
    """
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("BEGIN")
            
            for query, params in operations:
                cursor.execute(query, params)
            
            conn.commit()
            return True, "Transacción completada exitosamente"
    except sqlite3.IntegrityError as e:
        return False, f"Error de integridad: {str(e)}"
    except sqlite3.OperationalError as e:
        return False, f"Error operacional: {str(e)}"
    except Exception as e:
        return False, f"Error inesperado: {str(e)}"


def clear_database() -> None:
    """Elimina todos los datos de la base de datos (SOLO para desarrollo)."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pagos")
        cursor.execute("DELETE FROM detalle_venta")
        cursor.execute("DELETE FROM ventas")
        cursor.execute("DELETE FROM productos")
        cursor.execute("DELETE FROM clientes")
        cursor.execute("DELETE FROM metodos_pago")
        conn.commit()


if __name__ == "__main__":
    init_database()
    print(f"✓ Base de datos '{DB_NAME}' inicializada correctamente.")
