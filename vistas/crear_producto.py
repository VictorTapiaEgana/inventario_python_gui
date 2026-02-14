from tkinter import Toplevel, ttk
from tkinter import messagebox
from funciones.inventario import guardar_inventario
from utilidades.centrar_ventana import centrar_ventana

def validar_nombre(nombre):
    if nombre.isdigit() or len(nombre) == 0:
        return False
    return True

def validar_descripcion(descripcion):
    if len(descripcion) == 0:
        return False
    return True

def validar_precio(precio):
    if not precio.isdigit() or float(precio) <= 0:
        return False
    return True

def validar_stock(stock):
    if not stock.isdigit() or int(stock) < 0:
        return False
    return True

def validar_todos_los_datos(nombre, descripcion, precio, stock):
    errores = {}
    
    if not validar_nombre(nombre):
        errores['nombre'] = "El nombre no puede estar vacío ni contener solo números"
    
    if not validar_descripcion(descripcion):
        errores['descripcion'] = "La descripción no puede estar vacía"
    
    if not validar_precio(precio):
        errores['precio'] = "El precio debe ser mayor a 0"
    
    if not validar_stock(stock):
        errores['stock'] = "El stock debe ser mayor o igual a 0"
    
    return len(errores) == 0, errores


def crear_producto():
    
    ventana = Toplevel()
    ventana.title("Crear Producto")    
    ventana.resizable(False, False)

    centrar_ventana(ventana, 800, 600)

    frame =ttk.Frame(ventana, padding=30)
    frame.pack(fill="both", expand=True)

    ttk.Label(frame, 
              text="Crear Producto", 
              font=("Arial", 24, "bold", "underline")).pack(pady=(0, 20))

    ttk.Label(frame, text="Nombre:").pack(pady=(0, 5))
    entry_nombre = ttk.Entry(frame)
    entry_nombre.pack(pady=(0, 10))
    lbl_error_nombre = ttk.Label(frame, text="", foreground="red")
    lbl_error_nombre.pack(pady=(0, 5))
    
    ttk.Label(frame, text="Descripción:").pack(pady=(0, 5))
    entry_descripcion = ttk.Entry(frame)
    entry_descripcion.pack(pady=(0, 10))
    lbl_error_descripcion = ttk.Label(frame, text="", foreground="red")
    lbl_error_descripcion.pack(pady=(0, 5))
    
    ttk.Label(frame, text="Precio:").pack(pady=(0, 5))
    entry_precio = ttk.Entry(frame)
    entry_precio.pack(pady=(0, 10))
    lbl_error_precio = ttk.Label(frame, text="", foreground="red")
    lbl_error_precio.pack(pady=(0, 5))
    
    ttk.Label(frame, text="Stock:").pack(pady=(0, 5))
    entry_stock = ttk.Entry(frame)
    entry_stock.pack(pady=(0, 10))
    lbl_error_stock = ttk.Label(frame, text="", foreground="red")
    lbl_error_stock.pack(pady=(0, 5))
    
    def guardar_datos():
        nombre = entry_nombre.get()
        descripcion = entry_descripcion.get()
        precio = entry_precio.get()
        stock = entry_stock.get()
        
        es_valido, errores = validar_todos_los_datos(nombre, descripcion, precio, stock)
        
        if not es_valido:
            if 'nombre' in errores:
                lbl_error_nombre.config(text=errores['nombre'])
            else:
                lbl_error_nombre.config(text="")
            
            if 'descripcion' in errores:
                lbl_error_descripcion.config(text=errores['descripcion'])
            else:
                lbl_error_descripcion.config(text="")
                
            if 'precio' in errores:
                lbl_error_precio.config(text=errores['precio'])
            else:
                lbl_error_precio.config(text="")
                
            if 'stock' in errores:
                lbl_error_stock.config(text=errores['stock'])
            else:
                lbl_error_stock.config(text="")
        else:
            # Limpiar errores
            # lbl_error_nombre.config(text="")
            # lbl_error_descripcion.config(text="")
            # lbl_error_precio.config(text="")
            # lbl_error_stock.config(text="")
            producto_a_guardar = {
                "nombre": nombre,
                "descripcion": descripcion,
                "precio": int(precio),
                "stock": int(stock)
            }

            guardar_inventario(producto_a_guardar)            
            messagebox.showinfo("Éxito", "Producto guardado correctamente")            

    
    ttk.Button(frame, text="✔ Guardar", command=guardar_datos).pack(pady=(20, 0))
    ttk.Button(frame, text="✖ Cerrar", command=ventana.destroy).pack(pady=(20, 0))