import shlex

#1. Clase Habilidad
class Habilidad:
  '''Abstracción del concepto de habilidad en un asistente.'''

  def __init__(self, nombre, descripcion=None):
    self.nombre = nombre
    # Si no nos dan descripción, usamos la documentación
    self.descripcion = descripcion or self.__doc__
    # La línea anterior es equivalente a escribir:
    # if descripcion:
    #   self.descripcion = descripcion
    # else:
    #   self.descripcion = self.__doc__

  def invocar(self):
    """Invocar la habilidad. No acepta parámetros"""
    print(f'Se ha invocado la habilidad {self.nombre}')

  def ayuda(self):
    """Devolver la descripción de la habilidad"""
    texto = self.descripcion or self.invocar.__doc__
    print(texto)

#4. Habilidad de conversión de Divisas
class Divisas(Habilidad):
  def __init__(self, *args, tasa=0.85, **kwargs):
    # La clase padre (Habilidad) se encarga de inicializar los atributos
    super().__init__(*args, **kwargs)
    # Una vez han sido inicializados los atributos, añadimos los específicos de esta clase (Divisas)
    self.tasa = tasa

  def invocar(self, cantidad):
    return round(float(cantidad) * self.tasa, 2)

#5. Menú interactivo
class Menu:
    '''Menú interactivo de gestión de habilidades.'''

    def __init__(self, habilidades):
        # habilidades es una LISTA
        # self.habilidades es un diccionario de nombre -> habilidad
        self.habilidades = {}
        for hab in habilidades:
            self.habilidades[hab.nombre] = hab

    def ayuda(self, habilidad=None):
        '''
        Muestra ayuda del uso del menú. Si no se especifica una habilidad,
        se muestra la ayuda general. Esta ayuda general muestra la lista
        de habilidades, una por línea, y la descripción de cada habilidad.

        Si se especifica una habilidad, se muestra su ayuda específica.
        '''
        if not habilidad:
            print("Habilidades disponibles:")
            for hab in self.habilidades.values():
                print(f"\t{hab.nombre}:\t{hab.descripcion}")
            return
        if habilidad not in self.habilidades:
            print(f"Habilidad no encontrada: {habilidad}")
            return
        self.habilidades[habilidad].ayuda()


    def lanzar(self):
        '''Recibe instrucciones del usuario en bucle.'''
        while True:
            linea = input('> ')
            if self.ejecutar(linea):
                break

    def convertir_linea(self, linea):
            '''Convierte una línea del usuario en comando + argumentos'''
            # tokens = shlex.split(linea)
            # comando = tokens[0]
            # args = tokens[1:]
            comando, *args = shlex.split(linea)
            return comando, args

    def ejecutar(self, linea):
        '''
        Recibe una línea del usuario y ejecuta la acción requerida

        Devuelve True cuando se desea parar la ejecución.
        '''
        comando, args = self.convertir_linea(linea)

        if comando == "salir":
            return True
        elif comando == "ayuda":
            if len(args) == 0:
                self.ayuda()
                return False
            else:
                hab = args[0]
                self.ayuda(hab)
                return

        elif comando not in self.habilidades:
            print("Comando no aceptado: ", comando)
            self.ayuda()
            return False

        hab = self.habilidades[comando]
        respuesta = hab.invocar(*args)
        if respuesta:
            print(respuesta)

    def emular(self, linea):
        '''Ejecuta una línea, mostrando por pantalla el comando'''
        print('>', linea)
        self.ejecutar(linea)

#6. Habilidades de la lista de la compra
class ListaDeLaCompra(Habilidad):
    """Gestión muy simple de lista de la compra"""
    def __init__(self, *args, **kwargs):
      super().__init__(*args, **kwargs)
      self.productos: list = []

    def invocar(self, *args):
        #el comando es lista
        if args[0] == "insertar":
            self.productos.append(" ".join(args[1:]))
        elif args[0] == "mostrar":
            for i, prod in enumerate(self.productos):
                print(f"{i}: {prod}")
        elif args[0] == "borrar":
            self.productos.pop(int(args[1]))
        elif args[0] == "cantidad":
            print(len(self.productos))
        else:
            print("Comando no reconocido.")

    def ayuda(self):
        print("Acepta las acciones: insertar, borrar, mostrar y cantidad")

#7. Habilidades con subcomandos
class HabilidadSubcomandos(Habilidad):
    '''Un tipo de habilidad que permite invocar varios sub-comandos'''

    def subcomandos(self):
        '''
        Devuelve un diccionario de subcomandos a funciones.
        
        p.e.:
            {
            'insertar': self.insertar_producto,
            'borrar': self.borrar_producto,
            }
        '''
        return {}

    def invocar(self, subcomando, *args):
        if subcomando not in self.subcomandos():
            self.ayuda()
        else:  
            self.subcomandos()[subcomando](*args)

    def ayuda(self):
        print("Comando:\t", self.nombre)
        print("Descripción:\t", self.descripcion)
        print("Subcomandos:")
        for sub, func in self.subcomandos().items():
            print(f'\t{sub}: {func.__doc__ or "No hay ayuda disponible"}')

# Descomentar para desarrollar el apartado de subcomandos
class ListaDeLaCompra(HabilidadSubcomandos):
    '''Gestión muy simple de lista de la compra'''

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.productos: list = []

    def subcomandos(self):
        return {
        'insertar': self.insertar,
        'borrar': self.borrar,
        'listar': self.listar,
        'cantidad': self.cantidad,
        }

    def insertar(self, producto):
        '''Insertar un producto nuevo'''
        self.productos.append(producto)

    def listar(self):
        '''Mostrar el listado de productos'''
        for i, producto in enumerate(self.productos):
            print(f"{i}: {producto}")

    def borrar(self, numero):
        '''Borrar un producto'''
        self.productos.pop(int(numero))

    def cantidad(self):
        '''Mostrar el número de productos en la lista'''
        print(len(self.productos))

#8. Refactorización de códigos
class Contador(Habilidad):
    #Refactorización de vocales
    """Contador de vocales"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def invocar(self, texto):
        """Contar el número de vocales en el texto."""
        contador = 0
        for letra in texto.lower():
            if letra in ['a', 'e','i','o','u','á','é','í','ó','ú']:
                contador += 1
        print(contador)

class DetectorPalindromos(Habilidad): 
    #Refactorización de Palíndromos
    """Detector de palíndromos."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def invocar(self, texto):
        """Detecta si el texto introducido es palíndromo."""
        minuscula: str = texto.lower()
        sin_espacios: str = minuscula.replace(" ", "")
        invertido: str = sin_espacios[::-1]
        #Si el texto invertido es igual que el original devuelve True y sino False
        if invertido == sin_espacios:
            print("Es palindromo")
        else:
            print("No es palindromo")

class ListaCompraP2(HabilidadSubcomandos):
    #Refactorización de Lista de la compra
    """Lista de la compra avanzada."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.productos = []

    def subcomandos(self):
        return {
        'insertar': self.insertar,
        'borrar': self.borrar,
        'listar': self.mostrar_productos,
        'cantidad': self.ordenar,
        'comprado': self.cambiar_estado
        }

    def insertar(self, nombre: str, precio: float | int = 0, categoria: str = "", etiquetas: tuple[str] = (), prioridad: int = 3, comprado: bool = False):
        '''Añade un producto nuevo a la lista con los parámetros dados.'''
        producto = {
            "nombre": nombre,
            "precio": float(precio),
            "categoría": categoria,
            "etiquetas": etiquetas,
            "prioridad": int(prioridad),
            "comprado": comprado
        }
        self.productos.append(producto)

    def borrar(self, indice):
        """Borra el producto en la posición indicada."""
        indice = int(indice)
        if 0 <= indice < len(self.productos):
            self.productos.pop(indice)
        else:
            print("No existe producto para el índice seleccionado")
    
    def actualizar_precio(self, indice, precio):
        """Actualiza el precio del producto con el índice dado."""
        indice = int(indice)
        if 0 <= indice < len(self.productos):
            self.productos[indice]["precio"] = precio
        else:
            print("No existe producto para el índice seleccionado")

    def cambiar_estado(self, indice):
        """Cambia el estado de comprado / no comprado del producto con el indice dado."""
        indice = int(indice)
        if 0 <= indice < len(self.productos):
            self.productos[indice]["precio"] = not self.productos[indice]["precio"]
        else:
            print("No existe producto para el índice seleccionado")

    def mostrar_productos(self, comprados=True, etiquetas=(), categorias=[]):
        '''
        Muestra por pantalla todos los productos con su información. Filtrando por estado, etiquetas y categorías.
        '''
        if len(self.productos) == 0:
                print("No hay productos")
        else: 
            for producto in self.productos:
                if producto["comprado"] and comprados == True:
                    continue
                elif etiquetas:    
                    conjunto1 = set(etiquetas)
                    conjunto2 = set(producto["etiquetas"])
                    if not conjunto1.issubset(conjunto2):
                        continue
                elif len(categorias) != 0:
                    if producto["categoria"] not in categorias:
                        continue

                datos = ""
                if producto["comprado"] == True:
                    datos += "[x]"
                else:
                    datos += "[ ]"
                asteriscos = "*"*producto["prioridad"]
                etiquetaSalida = ""
                for etiqueta in producto["etiquetas"]:
                    etiquetaSalida += "#" + etiqueta +" "
                guion = " - "
                datos += " " + producto["categoria"] + guion + producto["nombre"] + guion + asteriscos + guion + str(producto["precio"]) + "€" + guion + etiquetaSalida
                print(datos)
                
    def ordenar(self):
        '''
        Se ordena la lista de productos, poniendo aquellos con mayor prioridad al principio.
        Los productos ya comprados se colocan al final.
        '''
        for i in range(1, len(self.productos)):
            producto_actual = self.productos[i]
            j = i - 1
            while j >= 0 and (self.productos[j]["prioridad"] < producto_actual["prioridad"]) or (self.productos[j]["prioridad"] == producto_actual["prioridad"] and not self.productos[j]["prioridad"] and producto_actual["comprado"]):
                self.productos[j + 1] = self.productos[j]
                j -= 1
                self.productos[j + 1] = producto_actual

        listamover: list[int] = []
        for i in range(len(self.productos)):
            if self.productos[i]["comprado"]:
                listamover.append(i)
        for i in listamover:
            produ = self.productos.pop(i)
            self.productos.append(produ)

#9. Menús alternativos
class MenuComas(Menu):
    # Comando y argumentos separados por comas
    def convertir_linea(self, linea):
        comando, *args = linea.split(",")
        return comando, args

class MenuPrompt(Menu):
    #El símbolo al inicio de cada línea es configurable
    def __init__(self, *args, prompt=">", **kwargs):
        super().__init__(*args, **kwargs)
        self.prompt = prompt

    def emular(self, linea):
        """Ejecuta una línea, mostrando por pantalla el comando"""
        print(self.prompt, linea)
        self.ejecutar(linea)

    def lanzar(self):
        """Recibe instrucciones del usuario en bucle."""
        while True:
            linea = input(self.prompt + " ")
            if self.ejecutar(linea):
                break

class MenuPreguntas(Menu):
    ##Primero el comando a ejecutar y luego los argumentos uno a uno, hasta que uno esta en blanco
        def convertir_linea(self, linea):
            comando = linea.strip()
            i = 0
            args = []
            while True:
                arg = input(f"Argumento {i}: ")
                if not arg:
                    return comando, args
                args.append(arg)
                i += 1


#Pruebas
def prueba_menu_simple():
    #Prueba del menú interactivo (5)
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38, descripcion='Conversión de bitcoins a euros'),
        Divisas('euro2bitcoin', tasa=1/49929.38, descripcion='Conversión de euros a bitcoins')
    ]
    m = Menu(habilidades)
    m.emular('ayuda')
    m.emular('bitcoin2euro 100')
    m.emular('euro2bitcoin 1000')
    m.emular('ayuda noexiste')
    m.emular('ayuda bitcoin2euro')

def prueba_menu_subcomandos():
    #Prueba del menú de Subcomandos (7)
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38),
        Divisas('euro2bitcoin', tasa=1/49929.38),
        ListaDeLaCompra('listadelacompra', 'Gestión de la lista de la compra')
    ]
    m = Menu(habilidades)
    m.emular('ayuda')
    m.emular('ayuda listadelacompra')
    m.emular('listadelacompra insertar platanos')
    m.emular('listadelacompra insertar Pimientos')
    m.emular('listadelacompra listar')
    m.emular('listadelacompra borrar 0')
    m.emular('listadelacompra listar')

def prueba_menu_completo():
    #Prueba del código completo
    habilidades = [
        Divisas('bitcoin2euro', tasa=49929.38, descripcion='Conversión de bitcoins a euros'),
        Divisas('euro2bitcoin', tasa=1/49929.38, descripcion='Conversión de euros a bitcoins'),
        ListaDeLaCompra('listaCompraSimple'),
        ListaCompraP2('lista'),
        Contador('vocales'),
        DetectorPalindromos('palíndromo')
    ]

    m = Menu(habilidades)
    m.lanzar()

def prueba_Comas():
    #bitcoin2euro,1
    euro2bitcoin = Divisas(nombre="euro2bitcoin", tasa=1.06, descripcion="euro2bitcoin,1")
    bitcoin2euro = Divisas(nombre="bitcoin2euro", tasa= 0.95, descripcion="bitcoin2euro,1")
    vocales = Contador(nombre="vocales", descripcion="vocales,palabra")
    palindromo = DetectorPalindromos(nombre="palindromo", descripcion="palindromo,frase")
    lista = ListaDeLaCompra(nombre = "lista", descripcion="lista,insertar,producto o lista,borrar,indice o lista,cantidad o lista,listar")
    
    habilidades = [euro2bitcoin,bitcoin2euro,vocales,palindromo,lista]
    print("MenuComas:")
    MenuComas(habilidades).lanzar()

def prueba_Promt():
    #$$ bitcoin2euro 1
    euro2bitcoin = Divisas(nombre="euro2bitcoin", tasa=1.06, descripcion="euro2bitcoin 1")
    bitcoin2euro = Divisas(nombre="bitcoin2euro", tasa= 0.95, descripcion="bitcoin2euro 1")
    vocales = Contador(nombre="vocales", descripcion="vocales palabra")
    palindromo = DetectorPalindromos(nombre="palindromo", descripcion="palindromo frase")
    lista = ListaDeLaCompra(nombre = "lista", descripcion="lista insertar producto o lista borrar indice o lista cantidad o lista listar")
    
    habilidades = [euro2bitcoin,bitcoin2euro,vocales,palindromo,lista]
    print("\nMenuPrompt:")
    MenuPrompt(habilidades, prompt='$$ ').lanzar()

def prueba_Preguntas():
    #bitcoin2euro
    #Argumento 0: 1
    #Argumento 1:
    euro2bitcoin = Divisas(nombre="euro2bitcoin", tasa=1.06, descripcion="euro2bitcoin,1")
    bitcoin2euro = Divisas(nombre="bitcoin2euro", tasa= 0.95, descripcion="bitcoin2euro,1")
    vocales = Contador(nombre="vocales", descripcion="vocales,palabra")
    palindromo = DetectorPalindromos(nombre="palindromo", descripcion="palindromo,frase")
    lista = ListaDeLaCompra(nombre = "lista", descripcion="lista,insertar,producto o lista,borrar,indice o lista,cantidad o lista,listar")
    
    habilidades = [euro2bitcoin,bitcoin2euro,vocales,palindromo,lista]
    print("\nMenuPreguntas:")
    MenuPreguntas(habilidades).lanzar()

if __name__ == '__main__':
    #prueba_menu_simple()
    #prueba_menu_subcomandos()
    prueba_menu_completo()
    #prueba_Comas()
    #prueba_Promt()
    #prueba_Preguntas()
