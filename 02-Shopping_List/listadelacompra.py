'''
Módulo de gestión la lista de la compra

Un producto es un diccionario con las siguientes claves:

* nombre, prioridad, precio, etiquetas, categoria, comprado

Por ejemplo:

producto = {
  "nombre": "Huevo",
  "precio": 12.50,
  "etiquetas": ("huevos fritos", "empanada"),
  "categoria": "Alimentación",
  "comprado": False
}

En la parte 4 de está práctica veremos cómo transformar esto en una estructura más elegante.
'''

#1. Lista de la compra (diccionarios)
productos: list[dict] = []

def insertar(nombre: str, precio: float | int, categoria: str, etiquetas: list[str]=[], prioridad: int=3):
    '''
    Añade un producto nuevo a la lista con los parámetros dados
    '''
    producto = {
        'nombre': nombre,
        'precio': precio, 
        'categoria': categoria, 
        'etiquetas': etiquetas, 
        'prioridad': prioridad, #del 1 al 5 (1 poco urgente y 5 muy urgente)
        'comprado': False}
    productos.append(producto)


def borrar(indice: int):
    '''Borra de la lista el producto que se encuentra en la posición indicada'''
    if 0 <= indice < len(productos):
        productos.pop(indice)


def actualizar_precio(indice: int, precio: float):
    '''Actualiza el precio del producto con el índice dado'''
    if 0 <= indice < len(productos):
        productos[indice]['precio'] = precio


def cambiar_estado(indice: int):
    '''Cambia el estado del producto con el índice dado entre comprado o no'''
    if 0 <= indice < len(productos):
        productos[indice]['comprado'] = not productos[indice]['comprado']


def mostrar_productos(comprados: bool=True, etiquetas: list[str]=[], categorias: list[str]=[]):
    '''Muestra los productos que hay en la lista, en caso de no haber productos en la lista no hará nada'''
    #creamos un filtro por el que pasan los productos que queramos
    for producto in productos:
        # si no quieres mostrar los comprados y el producto esta comprado lo saltamos
        if comprados == False and producto["comprado"]:
            continue

        # el producto debe tener todas las etiquetas que filtres o se descartan
        if etiquetas:
            conjunto_solicitado = set(etiquetas)
            conjunto_producto = set(producto['etiquetas'])
            if not conjunto_solicitado.issubset(conjunto_producto):
                continue

        #el producto debe estar en alguna categoria que filtres o se descartan
        if len(categorias)!= 0:
            if producto['categoria'] not in categorias:
                continue
    
        #aqui tenemos los productos que pasan el filtro
        info: str = ""
        if producto["comprado"] == True:
            info += "[x]"
        else:
            info += "[ ]"

        #imprimimos los productos que pasan los filtros
        info += "- "
        info += producto["categoria"]
        info += "- "
        info += "- " + producto["nombre"]
        info += "- "
        info += "*"*producto["prioridad"]
        info += "- "
        info += str(producto["precio"])
        info += "€ "
        info += "- "
        info += "# "
        info += str(producto["etiquetas"])
        print(info)

#2. Ordenación de la lista de la compra
def ordenar():
    '''
    Se ordena la lista de productos, poniendo aquellos con mayor prioridad al principio.
    Los productos ya comprados se colocal al final.
    '''
    for i in range(1, len(productos)):
        actual = productos[i]
        j = i - 1

        # Comparar prioridades primero
        while j >= 0 and (
            (productos[j]['prioridad'] < actual['prioridad']) or
            (productos[j]['prioridad'] == actual['prioridad'])):
            productos[j + 1] = productos[j]
            j -= 1
            productos[j + 1] = actual
    
    #comparar estado de compra
    lista_para_mover: list[int] = []
    for i in range(len(productos)):
        if productos[i]["comprado"]:
            lista_para_mover.append(i)
    for i in lista_para_mover:
        prod = productos.pop(i)
        productos.append(prod)

#3. Menú de selección
acciones: dict = {
        "mostrar": mostrar_productos,
        "insertar": insertar,
        "borrar": borrar,
        "ordenar": ordenar,
        "actualizar": actualizar_precio,
        "comprado": cambiar_estado,
        }

print ("Menú interactivo")
def menu():
    '''
    Menú interactivo para modificar la lista de la compra.
    Acciones:

    -  mostrar
    -  insertar <nombre>; <precio>; <categoria>; <etiquetas separadas por comas>; <prioridad>
    -  borrar <indice>
    -  precio <numero>; <precio>
    -  comprado <numero>
    -  ayuda
    -  salir


    Por ejemplo:

    #-> mostrar
    #-> insertar Garbanzos; 0.68; Alimentación; ('cocido', 'hummus'); 3
    #-> insertar Hierbabuena; 1.5; Alimentación; ('cocktails',);  1
    #-> mostrar
    [ ] Alimentación - Garbanzos - *** - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails
    #-> comprado 0
    #-> mostrar
    [x] Alimentación - Garbanzos - *** - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails

    '''
    while True:
        comando = input("-> ").split()

        match comando[0]:

            case "mostrar":
                if len(productos) == 0:
                    print("No hay productos")
                else:
                    mostrar_productos()
            
            case "insertar":
                nombre= str(comando[1])
                precio = (comando[2])
                categorias = str(comando[3])
                etiquetas = comando[4].split(",")
                prioridad = int(comando[-1])
                insertar(nombre, precio, categorias, etiquetas, prioridad)
                print("Se ha añadido un producto a la lista de la compra")
                mostrar_productos()

            case "borrar":
                indice= int(comando[1])
                borrar(indice)
                print(f"Se ha borrado el producto {indice}")
                mostrar_productos()

            case "precio":
                indice= int(comando[1])
                precio= float(comando[2])
                actualizar_precio(indice, precio)
                print(f"Se ha actualizado el precio del producto {indice}")
                mostrar_productos()

            case "comprado":
                indice= int(comando[1])
                cambiar_estado(indice)
                print(f"Se ha cambiado el estado del producto {indice}")
                mostrar_productos()

            case "salir":
                print("¡Adios!")
                break

            case _:
                print("Ayuda:")
                print(menu.__doc__.strip())
            
                

#Pruebas manuales del código
def prueba_manual():
    print('Insertando 3 productos')
    insertar('Desmaquillante', 4.5, 'Cosméticos', ('fiesta', 'teatro'), 5)
    insertar('Garbanzos', 0.68, 'Alimentación', ('cocido', 'hummus'), 3)
    insertar('Hierbabuena', 1.5, 'Alimentación', ('cocktails', 'postres'), 1)

    seccion('Lista de la compra sin ordenar ni formatear')

    print(productos)

    seccion('Lista de la compra sin ordenar ni formatear (con cambio)')
    print('Cambiando un producto a comprado')
    cambiar_estado(0)
    print(productos)

    seccion('Lista de la compra sin ordenar')
    mostrar_productos()

    seccion('Lista de la compra filtradas')
    mostrar_productos(etiquetas=('cocido', ))

    seccion('Lista de la compra ordenadas')
    ordenar()
    mostrar_productos()

def seccion(texto):
    print()
    print('-' * 10, texto, '-' * 40)
    print()

def prueba_1():
    print('-- Debería estar vacía')
    mostrar_productos()
    insertar('Garganzos', 0.68, 'Alimentación', ['cocido', 'humus'], 3)
    insertar('Hierbabuena', 1.5, 'Alimentación', ['cocktails'], 1)
    print('-- Debería mostrar Garganzos y hierbabuena')
    mostrar_productos()
    cambiar_estado(1)
    print('-- Debería mostrar Garbanzos como comprados')
    mostrar_productos()
    borrar(0)
    print('-- Debería mostrar sólo Hierbabuena')
    mostrar_productos()

def prueba_2():
    productos.clear()
    insertar('Hierbabuena', 1.5, 'Alimentación', ['coctainls'], 1)
    insertar('Garganzos', 0.68, 'Alimentación', ['cocido', 'humus'], 3)
    print('-- Debería mostrar hierbabuena antes que garbanzos, porque se insertó antes')
    mostrar_productos()
  
    ordenar()
    print('-- Debería mostrar Garganzos antes, porque tiene prioridad mayor')
    mostrar_productos()
    cambiar_estado(0)
    print('-- Debería mostrar Hierbabuena antes, porque no está comprada')
    mostrar_productos()

    insertar('Garbanzos', 0.68, 'Alimentación', ['cocido', 'humus'], 3)
    insertar('Hierbabuena', 1.5, 'Alimentación', ['cocteles'], 5)
    insertar('Leche', 1.2, 'Lácteos', [], 5)
    insertar('Pan', 0.9, 'Panadería', [], 2)
    cambiar_estado(1)  # Marcar Hierbabuena como comprado
    ordenar()
    print("-- Después de ordenar:")
    mostrar_productos()
    menu()

def prueba_3():
    productos.clear()
    insertar('Garbanzos', 0.68, 'Alimentación', ['cocido', 'humus'], 3)
    insertar('Hierbabuena', 1.5, 'Alimentación', ['cocteles'], 5)
    actualizar_precio(0, 1)
    mostrar_productos()

# mostrar_productos(comprados=False)
# mostrar_productos(etiquetas=["desayuno"])
# mostrar_productos(categorias=["Limpieza"])

#Para probar el menú
if __name__ == "__main__":
    menu()