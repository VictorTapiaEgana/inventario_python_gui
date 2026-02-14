from tkinter import Toplevel, ttk
from funciones import inventario
from utilidades.centrar_ventana import centrar_ventana
from funciones.inventario import cargar_inventario


def ventana_inventario():

    ventana_tabla = Toplevel()
    ventana_tabla.title="Listado de Productos"
    ventana_tabla.attributes("-toolwindow", True)
    ventana_tabla.attributes("-topmost", True)

    centrar_ventana(ventana_tabla)
    
    frame_tabla  = ttk.Frame(ventana_tabla,padding=30)
    frame_tabla.pack(fill="both", expand=True)

    inventario = cargar_inventario()
    # print(inventario)

    ttk.Label(frame_tabla, 
             text="Listado de Productos", 
             font=("Arial", 24, "bold", "underline")).pack(pady=(0, 20))     

    
    tree = ttk.Treeview(frame_tabla, columns=("ID", "Nombre",'Descripcion', "Precio", "Stock"), show="headings")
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

    
    tree.tag_configure("bajo", foreground="red", font=("Arial", 10, "bold"))
    tree.tag_configure("normal", foreground="orange")
    tree.tag_configure("alto", foreground="green")
    
    
    scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    
    
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    # Cargar datos
    for producto in inventario:
        
        stock = producto.get("stock")

        if stock < 6:
            stock = f"{stock} (BAJO)"
            tag_asignado = "bajo"
        elif stock >= 6 and stock < 11:
            stock = f"{stock} (NORMAL)"
            tag_asignado = "normal"
        else:
            stock = f"{stock} (ALTO)"
            tag_asignado = "alto"


        tree.insert("", "end", values=(
            producto.get("id", ""),
            producto.get("nombre", ""),
            producto.get("descripcion", ""),
            f"${producto.get('precio')}",            
            stock
        ), tags=(tag_asignado,))

    menu_frame = ttk.Frame(ventana_tabla)
    menu_frame.pack(fill="x", pady=10)

    ttk.Label(menu_frame, text="* Stock bajo: menos de 6 unidades",font=("Arial", 10, "bold"),foreground="red").pack()
    ttk.Label(menu_frame, text="* Stock normal: entre 6 y 10 unidades",font=("Arial", 10, "bold"),foreground="orange").pack()
    ttk.Label(menu_frame, text="* Stock alto: más de 10 unidades",font=("Arial", 10, "bold"),foreground="green").pack()

    ttk.Button(menu_frame, text="Volver al Menú", command=ventana_tabla.destroy).pack(pady=10)