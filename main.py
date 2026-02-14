from tkinter import *
from tkinter import ttk 

from utilidades.centrar_ventana import centrar_ventana
from vistas import ver_inventario
from vistas.crear_producto import crear_producto
from vistas.modificar_producto import modificar_producto
from vistas.eliminar_producto import eliminar_producto

root= Tk()
root.title("Sistema de Inventario")
root.resizable(False, False)

centrar_ventana(root, 1024, 768)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
icono = PhotoImage(file="icon.png")
root.iconphoto(False, icono)

frm = ttk.Frame(root, padding=30)
frm.grid(column=0, row=0, sticky="nsew")

frm.columnconfigure(0, weight=1)

frm.rowconfigure(0, weight=1) # Espacio flexible arriba
frm.rowconfigure(3, weight=1) # Espacio flexible abajo


titulo = ttk.Label(frm, 
                   text="Sistema de Inventario", 
                   font=("Arial", 24, "bold", "underline"), 
                   foreground="green")

titulo.grid(column=0, row=1, pady=(0, 20)) 

menu_frame = ttk.Frame(frm)
menu_frame.grid(column=0, row=2)

# Añadimos botones al menú
ANCHO_BOTON = 22
ttk.Button(menu_frame, text="📦 Ver Inventario",width=ANCHO_BOTON,command=ver_inventario.ventana_inventario).grid(column=0, row=0, pady=5)
ttk.Button(menu_frame, text="➕ Añadir Producto",width=ANCHO_BOTON, command=crear_producto).grid(column=0, row=1, pady=5)
ttk.Button(menu_frame, text="✏ Modificar Producto",width=ANCHO_BOTON, command=modificar_producto).grid(column=0, row=2, pady=5)
ttk.Button(menu_frame, text="✖ Eliminar Producto",width=ANCHO_BOTON ,command=eliminar_producto).grid(column=0, row=3, pady=5)
ttk.Button(menu_frame, text="❌ Salir", command=root.destroy,width=ANCHO_BOTON).grid(column=0, row=4, pady=5)

root.mainloop()