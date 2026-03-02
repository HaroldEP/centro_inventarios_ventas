#!/bin/bash
# Script de instalación y configuración rápida
# Uso: bash setup.sh

echo "=================================="
echo "   CONFIGURACIÓN DEL PROYECTO"
echo "=================================="

# Detectar Python disponible
PYTHON_CMD=""
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ Error: Python 3 no está instalado"
    exit 1
fi

echo "✓ Python encontrado: $PYTHON_CMD"
echo "✓ Versión: $($PYTHON_CMD --version)"

# Crear base de datos
echo ""
echo "1️⃣  Inicializando base de datos..."
$PYTHON_CMD db.py

if [ ! -f "ventas.db" ]; then
    echo "❌ Error al crear la base de datos"
    exit 1
fi

echo "✓ Base de datos creada: ventas.db"

# Génération de datos de prueba (OPCIONAL)
echo ""
echo "2️⃣  ¿Deseas generar datos de prueba? (s/n) [s]"
read -r response
if [[ "$response" != "n" ]]; then
    echo "   Generando 50 clientes, 100 productos, 200 ventas..."
    $PYTHON_CMD seed.py --clientes 50 --productos 100 --ventas 200
fi

# Ejecutar tests
echo ""
echo "3️⃣  ¿Deseas ejecutar pruebas? (s/n) [s]"
read -r response
if [[ "$response" != "n" ]]; then
    echo "   Ejecutando pruebas..."
    $PYTHON_CMD test.py
fi

# Instalar dependencias opcionales
echo ""
echo "4️⃣  ¿Instalar dependencias opcionales? (pandas, faker) (s/n) [n]"
read -r response
if [[ "$response" == "s" ]]; then
    echo "   Instalando pandas y faker..."
    $PYTHON_CMD -m pip install -q pandas faker
    echo "   ✓ Dependencias instaladas"
fi

# Ver demostración
echo ""
echo "5️⃣  ¿Ver demostración? (s/n) [s]"
read -r response
if [[ "$response" != "n" ]]; then
    $PYTHON_CMD demo.py
fi

echo ""
echo "=================================="
echo "✅ CONFIGURACIÓN COMPLETADA"
echo "=================================="
echo ""
echo "📖 Próximos pasos:"
echo "   • Inicia la app: $PYTHON_CMD app.py"
echo "   • Genera más datos: $PYTHON_CMD seed.py --clientes 500 --productos 1000 --ventas 2000"
echo "   • Ve reportes: $PYTHON_CMD app.py → Opción 5"
echo "   • Exporta CSV: $PYTHON_CMD app.py → Opción 6"
echo ""
