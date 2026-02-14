from tkinter import ttk, Toplevel, messagebox
from utilidades.centrar_ventana import centrar_ventana
from funciones.inventario import cargar_inventario, modificar_producto_inventario


def seleccionar_producto (event, entry_id, entry_nombre, entry_descripcion, entry_precio, entry_stock):
    """
        Selecciona un producto de la tabla y lo muestra en el formulario de modificación
    """ 
    
    tabla = event.widget 
    
    seleccion = tabla.selection()
    if seleccion:
        item_id = seleccion[0]
        valores = tabla.item(item_id, "values")

        entry_id.configure(state="normal")
        entry_id.delete(0, "end")
        entry_id.insert(0, valores[0])
        entry_id.configure(state="readonly")

        entry_nombre.delete(0, "end")
        entry_nombre.insert(0, valores[1])

        entry_descripcion.delete(0, "end")
        entry_descripcion.insert(0, valores[2])
        
        entry_precio.delete(0, "end")
        entry_precio.insert(0, valores[3])
        
        entry_stock.delete(0, "end")
        entry_stock.insert(0, valores[4])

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
        errores['nombre'] = "El nombre es inválido"
    if not validar_descripcion(descripcion):
        errores['descripcion'] = "La descripción no debe estar vacía"
    if not validar_precio(precio):
        errores['precio'] = "El precio debe ser mayor a 0"
    if not validar_stock(stock):
        errores['stock'] = "El stock debe ser mayor o igual a 0"
    return len(errores) == 0, errores
    

def modificar_producto():
    
    ventana = Toplevel()
    ventana.title("Modificar Producto")    
    ventana.resizable(False, False)
    
    centrar_ventana(ventana, 800, 750)   

    frame_ventana = ttk.Frame(ventana, padding=30)
    frame_ventana.pack(fill="none", expand=True) 
    
    ttk.Label(frame_ventana, text="Modificar Producto", font=("Arial", 16, "bold")).pack(pady=10)
    ttk.Label(frame_ventana, text="(Click sobre el producto que desea modificar)", font=("Arial", 16, "bold")).pack(pady=10)

    frame_tabla = ttk.Frame(frame_ventana)
    frame_tabla.pack(fill="both", expand=True)
    
    tree = ttk.Treeview(frame_tabla, columns=("ID", "Nombre", "Descripcion", "Precio", "Stock"), show="headings")

    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")     
    tree.heading("Descripcion", text="Descripcion")     
    tree.heading("Precio", text="Precio")     
    tree.heading("Stock", text="Stock")     
    
    tree.column("ID", width=50,anchor="center")
    tree.column("Nombre", width=200)  
    tree.column("Descripcion", width=200)  
    tree.column("Precio", width=100)  
    tree.column("Stock", width=100)  

    scrollbar = ttk.Scrollbar(ventana, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)    
    
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    tree.bind("<<TreeviewSelect>>", lambda e: seleccionar_producto(e, entry_id, entry_nombre, entry_descripcion, entry_precio, entry_stock))
    
    for producto in cargar_inventario():
        
        tree.insert("", "end", values=(
            producto.get("id", ""),
            producto.get("nombre", ""),
            producto.get("descripcion", ""),
            producto.get("precio", ""),
            producto.get("stock", "")
        ))
    # FORMULARIO DE MODIFICACION
    frame_form = ttk.LabelFrame(frame_ventana, text=" Datos del Producto ", padding=20)
    frame_form.pack(fill="x", pady=20) 
    
    ttk.Label(frame_form, text="ID:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
    entry_id = ttk.Entry(frame_form,width=5)
    entry_id.grid(row=0, column=1, sticky="w", padx=5, pady=5)    

    
    ttk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="e", padx=5)
    entry_nombre = ttk.Entry(frame_form, width=50)
    entry_nombre.grid(row=1, column=1, sticky="w", padx=5)
    
    lbl_error_nombre = ttk.Label(frame_form, text="", foreground="red", font=("Arial", 8))
    lbl_error_nombre.grid(row=2, column=1, sticky="w", padx=5, pady=(0, 5))

    
    ttk.Label(frame_form, text="Descripcion:").grid(row=3, column=0, sticky="e", padx=5)
    entry_descripcion = ttk.Entry(frame_form, width=60)
    entry_descripcion.grid(row=3, column=1, sticky="w", padx=5)

    lbl_error_descripcion = ttk.Label(frame_form, text="", foreground="red", font=("Arial", 8))
    lbl_error_descripcion.grid(row=4, column=1, sticky="w", padx=5, pady=(0, 5))


    ttk.Label(frame_form, text="Precio:").grid(row=5, column=0, sticky="e", padx=5)
    entry_precio = ttk.Entry(frame_form, width=10)
    entry_precio.grid(row=5, column=1, sticky="w", padx=5)

    lbl_error_precio = ttk.Label(frame_form, text="", foreground="red", font=("Arial", 8))
    lbl_error_precio.grid(row=6, column=1, sticky="w", padx=5, pady=(0, 5))

    
    ttk.Label(frame_form, text="Stock:").grid(row=7, column=0, sticky="e", padx=5)
    entry_stock = ttk.Entry(frame_form, width=10)
    entry_stock.grid(row=7, column=1, sticky="w", padx=5)

    lbl_error_stock = ttk.Label(frame_form, text="", foreground="red", font=("Arial", 8))
    lbl_error_stock.grid(row=8, column=1, sticky="w", padx=5, pady=(0, 5))

    
    btn_frame = ttk.Frame(frame_ventana)
    btn_frame.pack(fill="x")

    def guardar_datos():
       id = entry_id.get()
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
            producto_a_guardar = {
                "id": int(id),
                "nombre": nombre,
                "descripcion": descripcion,
                "precio": int(precio),
                "stock": int(stock)
           }

            print(producto_a_guardar)

            modificar_producto_inventario(producto_a_guardar)            
            messagebox.showinfo("Éxito", "Producto guardado correctamente") 
    
      
    ttk.Button(btn_frame, text="Guardar Cambios", command=guardar_datos).pack(side="right", padx=5)
    ttk.Button(btn_frame, text="Cerrar", command=ventana.destroy).pack(side="right", padx=5)