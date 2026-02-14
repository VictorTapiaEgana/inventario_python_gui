import json

def cargar_inventario()->list[dict[str,str | int]]:
    """
        Carga el inventario desde el archivo de texto.
        Retorna una lista de productos.
    """
    
    try:
        with open("datos/inventario.txt", 'r',encoding='utf-8') as archivo:

            datos = json.load(archivo)
            return datos

    except (FileNotFoundError, json.JSONDecodeError):
        return [] 

def guardar_inventario(producto_nuevo)->None:
    """
        Guarda el inventario en el archivo de texto.
    """
    inventario:list[dict[str,str | int]] = cargar_inventario()
    
    # Obtener el último ID y sumarle 1
    if inventario:
        ultimo_id = max(producto.get('id', 0) for producto in inventario if 'id' in producto)
        nuevo_id = ultimo_id + 1
    else:
        nuevo_id = 1
    
    # Agregar el ID al producto nuevo
    producto_nuevo['id'] = nuevo_id
    
    inventario.append(producto_nuevo)

    try:

        with open("datos/inventario.txt", 'w',encoding='utf-8') as archivo:
            json.dump(inventario, archivo, indent=4)        

    except Exception as e:

        print(f"Error al guardar el inventario \nReintente nuevamente. {e}")

def modificar_producto_inventario(producto_nuevo):
    """
        Modifica un producto en el inventario.
    """
    inventario:list[dict[str,str | int]] = cargar_inventario()
    
    for i, producto in enumerate(inventario):
        if producto.get('id') == producto_nuevo.get('id'):
            inventario[i] = producto_nuevo
            break
    
    try:
        with open("datos/inventario.txt", 'w',encoding='utf-8') as archivo:
            json.dump(inventario, archivo, indent=4)        
    except Exception as e:
        print(f"Error al guardar el inventario \nReintente nuevamente. {e}")

def eliminar_por_id(id_producto):
    """
        Elimina un producto por su id.
    """
    inventario:list[dict[str,str | int]] = cargar_inventario()
    
    for i, producto in enumerate(inventario):
        if int(producto.get('id')) == int(id_producto):
            inventario.pop(i)
            break
    
    try:
        with open("datos/inventario.txt", 'w',encoding='utf-8') as archivo:
            json.dump(inventario, archivo, indent=4)        
    except Exception as e:
        print(f"Error al guardar el inventario \nReintente nuevamente. {e}")
    

    