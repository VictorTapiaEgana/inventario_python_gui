from tkinter import Toplevel, messagebox, ttk
from utilidades.centrar_ventana import centrar_ventana
from funciones.inventario import cargar_inventario, eliminar_por_id

def seleccionar_producto(event, tree):

    seleccion = tree.selection()

    if seleccion:

        item = tree.item(seleccion[0])

        global id_a_eliminar 

        id_a_eliminar =int(item["values"][0]) 
            

def btn_eliminar():
    
    eliminar_por_id(id_a_eliminar)
    messagebox.showinfo("Éxito", "Producto eliminado correctamente") 

    
def eliminar_producto():    
    
    ventana = Toplevel()
    ventana.title("Eliminar Producto")    
    ventana.resizable(False, False)
    
    centrar_ventana(ventana, 800, 750)   

    frame_ventana = ttk.Frame(ventana, padding=30)
    frame_ventana.pack(fill="none", expand=True) 
    
    ttk.Label(frame_ventana, text="Eliminar Producto", font=("Arial", 16, "bold")).pack(pady=10)
    ttk.Label(frame_ventana, text="(Click sobre el producto que desea eliminar)", font=("Arial", 16, "bold")).pack(pady=10)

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
    tree.column("Descripcion", width=300)  
    tree.column("Precio", width=100,anchor="center")  
    tree.column("Stock", width=100,anchor="center")  
    
    tree.pack(fill="both", expand=True)
    
    # Cargar datos en la tabla
    datos = cargar_inventario()
    for producto in datos:
        tree.insert("", "end", values=(
            producto["id"],
            producto["nombre"],
            producto["descripcion"],
            producto["precio"],
            producto["stock"]
        ))
    
    # Vincular el evento de selección a la función
    tree.bind("<ButtonRelease-1>", lambda event: seleccionar_producto(event, tree))
    
    # Botones
    btn_frame = ttk.Frame(frame_ventana)
    btn_frame.pack(fill="x", pady=10)
    
    ttk.Button(btn_frame, text="Eliminar", command=lambda: btn_eliminar()).pack(side="right", padx=5)
    ttk.Button(btn_frame, text="Cancelar", command=ventana.destroy).pack(side="right", padx=5)