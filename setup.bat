@echo off
REM Script de instalación para Windows
REM Uso: setup.bat

setlocal enabledelayedexpansion

echo ====================================
echo    CONFIGURACION DEL PROYECTO
echo ====================================

REM Detectar Python disponible
python --version >nul 2>&1
if %errorlevel% neq 0 (
    python3 --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo XXX Error: Python 3 no está instalado
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=python3
    )
) else (
    set PYTHON_CMD=python
)

echo.
echo V Python encontrado: %PYTHON_CMD%
for /f "tokens=*" %%i in ('%PYTHON_CMD% --version') do set VERSION=%%i
echo V Versión: %VERSION%

REM Crear base de datos
echo.
echo 1^^) Inicializando base de datos...
%PYTHON_CMD% db.py

if not exist "ventas.db" (
    echo XXX Error al crear la base de datos
    pause
    exit /b 1
)

echo V Base de datos creada: ventas.db

REM Generar datos de prueba
echo.
set /p GENERAR="2^^) Deseas generar datos de prueba? (s/n) [s] "
if /i "!GENERAR!"=="n" (
    goto skip_seed
)

echo    Generando 50 clientes, 100 productos, 200 ventas...
%PYTHON_CMD% seed.py --clientes 50 --productos 100 --ventas 200
:skip_seed

REM Ejecutar tests
echo.
set /p TESTS="3^^) Deseas ejecutar pruebas? (s/n) [s] "
if /i "!TESTS!"=="n" (
    goto skip_tests
)

echo    Ejecutando pruebas...
%PYTHON_CMD% test.py
:skip_tests

REM Instalar dependencias opcionales
echo.
set /p DEPS="4^^) Instalar dependencias opcionales? pandas, faker (s/n) [n] "
if /i "!DEPS!"=="s" (
    echo    Instalando pandas y faker...
    %PYTHON_CMD% -m pip install -q pandas faker
    echo    V Dependencias instaladas
)

REM Ver demostración
echo.
set /p DEMO="5^^) Ver demostración? (s/n) [s] "
if /i "!DEMO!"=="n" (
    goto skip_demo
)

%PYTHON_CMD% demo.py
:skip_demo

echo.
echo ====================================
echo V CONFIGURACION COMPLETADA
echo ====================================
echo.
echo 11 Próximos pasos:
echo    * Inicia la app: %PYTHON_CMD% app.py
echo    * Genera más datos: %PYTHON_CMD% seed.py --clientes 500 --productos 1000 --ventas 2000
echo    * Ve reportes: %PYTHON_CMD% app.py -^> Opción 5
echo    * Exporta CSV: %PYTHON_CMD% app.py -^> Opción 6
echo.
pause
