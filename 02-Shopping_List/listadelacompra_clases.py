class Producto:
    def __init__(self, nombre: str, precio: float | int, categoria: str, etiquetas: tuple = (), prioridad: int = 3):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.etiquetas = etiquetas 
        self.prioridad = prioridad
        self.comprado = False


class ListaCompra:
    def __init__(self):
        self.productos: list[Producto] = []

    def insertar(self, nombre: str, precio: float | int, categoria: str, etiquetas: tuple = (), prioridad: int = 3):
        etiquetastupla = list(etiquetas)
        for i in range(0, (len(etiquetastupla))):
            etiquetastupla[i]=etiquetastupla[i].strip("(,;)'")
            #elimina espacios u caracteres al principio y final del texto
        producto = Producto(nombre, precio, categoria, tuple(etiquetastupla), prioridad)
        self.productos.append(producto)

    def borrar(self, indice: int):
        if 0 <= indice < len(self.productos):
            self.productos.pop(indice)

    def actualizar_precio(self, indice: int, precio: float):
        if 0 <= indice < len(self.productos):
            self.productos[indice].precio = float(precio)
            
    def cambiar_estado(self, indice: int):
        if 0 <= indice < len(self.productos):
            if self.productos[indice].comprado == False:
                self.productos[indice].comprado = True
            else:
                self.productos[indice].comprado = False
            
    def mostrar_productos(self, comprados:bool  = False, etiquetas:tuple=(), categorias: list = []):
            if len(self.productos) == 0:
                print("No hay productos")
            else: 
                for producto in self.productos:
                    if producto.comprado and comprados == True:
                        continue
                    elif etiquetas:    
                        conjunto1 = set(etiquetas)
                        conjunto2 = set(producto.etiquetas)
                        if not conjunto1.issubset(conjunto2):
                            #confirma que todos los elementos de un conjunto estan en el otro tambien
                            continue
                    elif len(categorias) != 0:
                        if producto.categoria not in categorias:
                            continue


                    info = ""
                    if producto.comprado == True:
                        info += "[x]"
                    else:
                        info += "[ ]"
                    asteriscos = "*"*producto.prioridad
                    etiquetaSalida = ""
                    for etiqueta in producto.etiquetas:
                        etiquetaSalida += "#" + etiqueta +" "
                    guion = " - "
                    info += " " + producto.categoria + guion + producto.nombre + guion + asteriscos + guion + str(producto.precio) + "€" + guion + etiquetaSalida
                    print(info)
                    
    def ordenar(self):
        '''
        Se ordena la lista de productos, poniendo aquellos con mayor prioridad al principio.
        Los productos ya comprados se colocal al final.
        '''
        for i in range(1, len(self.productos)):
            producto_actual = self.productos[i]
            j = i - 1
            while j >= 0 and (self.productos[j].prioridad < producto_actual.prioridad) or (self.productos[j].prioridad == producto_actual.prioridad and not self.productos[j].prioridad and producto_actual.comprado):
                self.productos[j + 1] = self.productos[j]
                j -= 1
                self.productos[j + 1] = producto_actual

        listamover: list[int] = []
        for i in range(len(self.productos)):
            if self.productos[i].comprado:
                listamover.append(i)
        for i in listamover:
            produ = self.productos.pop(i)
            self.productos.append(produ)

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
    #-> insertar Hierbabuena; 1.5; Alimentación; ('cocktails');  1
    #-> mostrar
    [ ] Alimentación - Garbanzos - *** - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails
    #-> comprado 0
    #-> mostrar
    [x] Alimentación - Garbanzos - *** - 0.68 € - #cocido #hummus
    [ ] Alimentación - Hierbabuena - * - 1.5 € - #cocktails
    '''
    lista_compra = ListaCompra()
    print("Menú de la lista de la compra de clases:")

    while True:
        comando: list[str] = input("-> ").split()

        match comando [0]:
            case "mostrar":
                lista_compra.ordenar()
                lista_compra.mostrar_productos()

            case "insertar":
                nom = comando[1].split(";")
                nombre = str(nom[0])
                prec = (comando[2].split(";"))
                precio = float(prec[0])
                cate = (comando[3].split(";"))
                categoria = (cate[0])
                etiquetas = comando[4:-1]
                prioridad = int(comando[-1])
                lista_compra.insertar(nombre, precio, categoria, etiquetas, prioridad)

            case "borrar":
                indice = int(comando[1])
                lista_compra.borrar(indice)
            
            case "precio":
                ind = (comando[1].split(";"))
                indice = int(ind[0])
                precio = float(comando[2])
                lista_compra.actualizar_precio(indice, precio)

            case "comprado":
                indice = int(comando[1])
                lista_compra.cambiar_estado(indice)

            case "salir":
                print("Adios")
                break

            case _:
                print("Comando no reconocido")
                print(menu.__doc__.strip())

def prueba_manual():
    lista_compra = ListaCompra()
    print('Insertando 3 productos')
    lista_compra.insertar('Desmaquillante', 4.5, 'Cosméticos', ['fiesta', 'teatro'], 5)
    lista_compra.insertar('Garbanzos', 0.68, 'Alimentación', ['cocido', 'hummus'], 3)
    lista_compra.insertar('Hierbabuena', 1.5, 'Alimentación', ['cocktails', 'postres'], 1)

    seccion('Lista de la compra sin ordenar ni formatear')

    print(lista_compra.productos)

    seccion('Lista de la compra sin ordenar ni formatear (con cambio)')
    print('Cambiando un producto a comprado')
    lista_compra.cambiar_estado(0)
    print(lista_compra.productos)

    seccion('Lista de la compra sin ordenar')
    lista_compra.mostrar_productos()

    seccion('Lista de la compra filtradas')
    lista_compra.mostrar_productos(etiquetas=('cocido', ))

    seccion('Lista de la compra ordenadas')
    lista_compra.ordenar()
    lista_compra.mostrar_productos()


def seccion(texto):
    print()
    print('-' * 10, texto, '-' * 40)
    print()


if __name__ == "__main__":
    #prueba_manual()
	menu()