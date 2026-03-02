"""
Módulo de análisis de datos.
Exporta datos a CSV y realiza análisis usando pandas (opcional).

Uso:
    python analysis.py
"""

import csv
import os
from typing import List, Dict
import reports
import db


def exportar_clientes_csv(nombre_archivo: str = "clientes.csv") -> bool:
    """Exporta todos los clientes a CSV."""
    try:
        import repositories as repo
        clientes = repo.listar_clientes()
        
        if not clientes:
            return False
        
        claves = list(clientes[0].keys())
        
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=claves)
            writer.writeheader()
            writer.writerows(clientes)
        
        return True
    except Exception as e:
        print(f"Error exportando clientes: {e}")
        return False


def exportar_productos_csv(nombre_archivo: str = "productos.csv") -> bool:
    """Exporta todos los productos a CSV."""
    try:
        import repositories as repo
        productos = repo.listar_productos()
        
        if not productos:
            return False
        
        claves = list(productos[0].keys())
        
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=claves)
            writer.writeheader()
            writer.writerows(productos)
        
        return True
    except Exception as e:
        print(f"Error exportando productos: {e}")
        return False


def exportar_resumen_ventas_csv(nombre_archivo: str = "resumen_ventas.csv") -> bool:
    """Exporta el resumen de ventas a CSV."""
    try:
        datos = reports.reporte_resumen_ventas_vista()
        
        if not datos:
            return False
        
        claves = list(datos[0].keys())
        
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=claves)
            writer.writeheader()
            writer.writerows(datos)
        
        return True
    except Exception as e:
        print(f"Error exportando resumen de ventas: {e}")
        return False


def exportar_todos_los_reportes(directorio: str = ".") -> None:
    """Exporta todos los reportes a archivos CSV."""
    print("📊 Exportando reportes a CSV...\n")
    
    archivos_generados = []
    
    # 1. Resumen de ventas
    archivo = os.path.join(directorio, "reporte_resumen_ventas.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_resumen_ventas_vista()
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    # 2. Total por cliente
    archivo = os.path.join(directorio, "reporte_total_por_cliente.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_total_por_cliente()
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    # 3. Productos más vendidos
    archivo = os.path.join(directorio, "reporte_productos_vendidos.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_productos_mas_vendidos(limite=500)
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    # 4. Clientes sin compras
    archivo = os.path.join(directorio, "reporte_clientes_sin_compras.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_clientes_sin_compras()
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    # 5. Recaudación por método
    archivo = os.path.join(directorio, "reporte_recaudacion_por_metodo.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_recaudacion_por_metodo_pago()
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    # 6. Productos bajo stock
    archivo = os.path.join(directorio, "reporte_bajo_stock.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_productos_bajo_stock(umbral=20)
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    # 7. Top clientes
    archivo = os.path.join(directorio, "reporte_top_clientes.csv")
    print(f"  Exportando: {archivo}")
    try:
        datos = reports.reporte_top_clientes_por_compras(limite=100)
        if datos:
            claves = list(datos[0].keys())
            with open(archivo, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=claves)
                writer.writeheader()
                writer.writerows(datos)
            archivos_generados.append(archivo)
            print(f"    ✓ {len(datos)} registros")
    except Exception as e:
        print(f"    ✗ Error: {e}")
    
    print(f"\n✅ {len(archivos_generados)} reportes exportados correctamente")
    return


def intentar_analisis_pandas() -> None:
    """Intenta hacer análisis con pandas si está disponible."""
    try:
        import pandas as pd
        
        print("\n📈 Realizando análisis con Pandas...\n")
        
        # Leer resumen de ventas
        df = pd.read_csv("reporte_resumen_ventas.csv")
        
        print("=== Estadísticas Generales ===")
        print(f"Total de ventas: {len(df)}")
        print(f"Ingresos totales: ${df['total'].sum():.2f}")
        print(f"Promedio por venta: ${df['total'].mean():.2f}")
        print(f"Venta máxima: ${df['total'].max():.2f}")
        print(f"Venta mínima: ${df['total'].min():.2f}")
        
        print("\n=== Clientes con Mayor Gasto ===")
        top_clientes = df.groupby('cliente')['total'].agg(['sum', 'count']).sort_values('sum', ascending=False).head(10)
        for cliente, row in top_clientes.iterrows():
            print(f"  {cliente}: ${row['sum']:.2f} ({int(row['count'])} compras)")
        
    except ImportError:
        print("⚠️  Pandas no está instalado. Análisis avanzado deshabilitado.")
        print("   Para habilitar: pip install pandas")
    except Exception as e:
        print(f"⚠️  Error en análisis: {e}")


def mostrar_menu_analisis() -> None:
    """Muestra menú interactivo de análisis."""
    while True:
        print("\n" + "="*50)
        print("📊 MENÚ DE ANÁLISIS Y EXPORTACIÓN")
        print("="*50)
        print("1. Exportar todos los reportes (CSV)")
        print("2. Análisis con Pandas (si está disponible)")
        print("3. Exportar solo resumen de ventas")
        print("4. Exportar clientes")
        print("5. Exportar productos")
        print("6. Volver al menú principal")
        print("="*50)
        
        opcion = input("Selecciona una opción: ").strip()
        
        if opcion == "1":
            exportar_todos_los_reportes()
        elif opcion == "2":
            intentar_analisis_pandas()
        elif opcion == "3":
            if exportar_resumen_ventas_csv():
                print("✓ CSV exportado: reporte_resumen_ventas.csv")
            else:
                print("✗ Error al exportar")
        elif opcion == "4":
            if exportar_clientes_csv():
                print("✓ CSV exportado: clientes.csv")
            else:
                print("✗ Error al exportar")
        elif opcion == "5":
            if exportar_productos_csv():
                print("✓ CSV exportado: productos.csv")
            else:
                print("✗ Error al exportar")
        elif opcion == "6":
            break
        else:
            print("❌ Opción no válida")


if __name__ == "__main__":
    mostrar_menu_analisis()
