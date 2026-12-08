#1. Conversor de criptomonedas
EURO_BITCOIN_RATE = 44471.78

def euros_a_bitcoins(euros: int | float) -> int | float:
  #Convierte una cantidad de euros a bitcoins. 1 bitcoin = 44570.17 €
  convertido = (((euros))/EURO_BITCOIN_RATE)
  return(round(convertido, 2))

def bitcoins_a_euros(bitcoins: int | float) -> int | float:
  #Convierte una cantidad de bitcoins a euros. 1 bitcoin = 44570.17 €
  convertido = (((bitcoins))*EURO_BITCOIN_RATE)
  return(round(convertido, 2))


#2. Contador de vocales
def contar_vocales(texto: str) -> int:
  '''Devuelve el número de vocales que tiene el texto dado.'''
  texto: str = texto.lower()
  vocales: str = 'aeiouáéíóú'
  contador: int = 0
  for i in texto:
    if i in vocales:
        contador +=1
  return contador
    


#3. Detector de palindrómos
def es_palindromo(texto: str) -> bool:
  '''Detecta si un texto es palíndromo o no'''
  minuscula: str = texto.lower()
  sin_espacios: str = minuscula.replace(" ", "")
  invertido: str = sin_espacios[::-1]
  #Si el texto invertido es igual que el original devuelve True y sino False
  return invertido == sin_espacios


#4. Detector de máximos de temperatura
def max_temperaturas(temperaturas: list[float], umbral: float) -> list[float]:
  '''Detecta qué mediciones de temperatura han superado el umbral dado'''
  
  #Esta lista vacía es para guardar las temperaturas que superan el umbral
  temperaturas_altas: list = []

  #Este bucle for es para revisar las temperaturas de la lista
  for temperatura in temperaturas:
    if temperatura > umbral:
      temperaturas_altas.append(temperatura) #si la temperatura supera el umbral la ponemos en la lista
  return temperaturas_altas



#5. Lista de la compra
productos: list[str] = []

def insertar(producto: str) -> None:
  '''Añade un producto a la lista'''
  productos.append(producto)
  print(f"El producto '{producto}' ha sido añadido a la lista.")

def borrar(numero: int) -> None:
  '''Borra el producto en el índice dado de lista de productos.'''
  if 0 <= numero < len(productos):
    producto_borrado = productos.pop(numero)
    print(f"El producto '{producto_borrado}' ha sido eliminado.")
  else:
    #Como el índice es ínvalido no se puede borrar el producto
      print("No se puede borrar el producto.")

def mostrar_productos() -> None:
  '''Muestra la lista de productos con sus índices.'''
  if productos:
    for i, producto in enumerate(productos):
      print(f"{i}. {producto}")
  else:
      print("No hay productos")

def cantidad() -> int:
  '''Devuelve el número de productos.'''
  return len(productos)


#7. Menú de selección
def menu() ->None:
    print ("Menú interactivo")
    while True:
          comando: list[str] = input("-> ").split() 

          #menú de convertir euros/bitcoins
          if comando [0] == "convertir":
              if comando [1] == "euros":
                  print(euros_a_bitcoins(float(comando [2])))
              elif comando [1] == "bitcoins":
                  print(bitcoins_a_euros(float(comando [2])))

              #menú de contar vocales    
          elif comando [0] == "contar":
              contador = 0
              for i in comando[1:]:
                  minuscula = i.lower()
                  vocales = contar_vocales(minuscula)
                  contador += vocales
              print(contador)

              #menú de palindromos
          elif comando [0] == "palindromo":
              letras: list = []
              for i in comando[1:]:
                  texto = str(i.lower())
                  letras.append(texto)
              sin_espacios = " ".join(letras)
              print(es_palindromo(sin_espacios))

          #menú de temperaturas
          elif comando[0] == "temperaturas":
              temps_string: list[str] = comando[1].split(',')
              temperaturas: list[float] = [float(elemento) for elemento in temps_string]
              umbral: float = float(comando [-1])
              print(max_temperaturas(temperaturas, umbral))
          
          #salir del menú
          elif comando[0] == 'salir':
              print("¡Adios!")
              break

          #menú de productos
          elif "productos" == comando[0]:
              if len(comando) > 1:
                  if "nuevo" == comando[1]:
                          prod = comando[2:]
                          prod = str(" ".join(prod))
                          insertar(prod)  
                          mostrar_productos()

                  elif "borrar" == comando[1]:
                      indice = int(comando[2])
                      borrar(indice)
                      mostrar_productos()
              elif len(comando) == 1:
                  mostrar_productos()
          else:
             print("Comando no reconocido")
          
#Pruebas
if __name__ == '__main__':
    menu()