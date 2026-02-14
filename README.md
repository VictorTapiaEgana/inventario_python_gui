# Documentación Técnica

## Visión General
Sistema de gestión de inventario con interfaz gráfica para CRUD de productos.

## Arquitectura
Patrón MVC simplificado con separación por carpetas:
- **Vistas**: Componentes GUI en Tkinter
- **Funciones**: Lógica de negocio y persistencia
- **Datos**: Almacenamiento en JSON

Flujo: main.py → vistas → funciones → datos/inventario.txt

## Stack Técnico
- Python 3.x
- Tkinter/ttk (interfaz gráfica)
- JSON (persistencia de datos)
- File system (almacenamiento local)

## Puntos de Entrada
- `main.py` - Aplicación principal y menú inicial
- `vistas/ver_inventario.py` - Listado de productos
- `funciones/inventario.py` - Lógica CRUD
- `datos/inventario.txt` - Base de datos JSON

## Configuración Rápida
```bash
python main.py
```

No requiere dependencias externas beyond Python standard library.

## Restricciones
- Almacenamiento local en archivo JSON
- Interfaz de escritorio única (no web)
- Sin validación de datos compleja
- Escalabilidad limitada a archivo único
