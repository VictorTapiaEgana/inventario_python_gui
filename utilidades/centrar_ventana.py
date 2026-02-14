
def centrar_ventana(ventana, ancho=1024, alto=768):
    # Obtener el ancho y alto de la pantalla del usuario
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()

    # Calcular las coordenadas X e Y para que la ventana quede centrada
    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)

    # Configurar la geometría: "ancho x alto + x + y"
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")