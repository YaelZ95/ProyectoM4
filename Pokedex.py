#Importacion de librerias
import requests #Para solicitar datos de la API
import json #Para la escritura de archivos JSON
import os #Para el acceso y creacion de la carpeta pokedex
from IPython.display import Image, HTML #Para mostrar imagen desde una URL (al menos desde entornos especificos)

#Variables para la simplificacion de datos
save_data = { #Diccionario para los datos del pokemon
    "name": "", #Nombre del pokemon
    "image": "", #Imagen del pokemon
    "weight": 0.0, #Peso del pokemon
    "height": 0.0, #Altura del pokemon
    "moves": [], #Movimientos del pokemon
    "abilities": [], #Habilidades del pokemon
    "types": [] #Tipos del pokemon
}

check = False #Comprobador de pokemon existente
URL = "https://pokeapi.co/api/v2/pokemon/" #URL de la PokeAPI

def pokemon_check(): #Comprueba que el pokemon se encuentra en la API
    response = requests.get(URL+save_data["name"]) #Solicita el recurso por parte de la API

    if response.status_code == 404: #Si el codigo de estado del recurso arroja el valor 404
        #Significa que el pokemon no existe y arroja un mensaje de error
        print("Pokemon no encontrado")
        #Regresa este estado para volver a preguntar por otro pokemon
        return False
    else: #De lo contrario comienza a obtener los datos del pokemon
        obtener_datos(response)
        return True

def obtener_datos(res=""): #Obtiene los datos del pokemon

    data = res.json() #Lee el recurso obtenido en formato JSON
    
    #Registra la direccion URL de la imagen frontal del pokemon
    save_data["image"] = data["sprites"]["front_default"]

    #Registra el peso del pokemon adaptandolo a los valores correctos
    save_data["weight"] = float(data["weight"]/10)

    #Registra la altura del pokemon adaptandolo a valores correctos
    save_data["height"] = float(data["height"]/10)

    #Por cada movimiento que exista los añade en la lista de movimientos
    for move in data["moves"]:
        save_data["moves"].append(move["move"]["name"])
    
    #Por cada habilidad que exista los añade en la lista de habilidades
    for ability in data["abilities"]:
        save_data["abilities"].append(ability["ability"]["name"])
    
    #Por cada tipo que exista los añade en la lista de tipos
    for type in data["types"]:
        save_data["types"].append(type["type"]["name"])
    
    imprimir_datos() #Imprime los datos en la consola
    guardar_datos_json() #Guarda los datos registrados en un archivo JSON dentro de la carpeta pokedex
    
def guardar_datos_json():
    #Indica la carpeta donde se encuentra este programa
    programa_carpeta = os.path.dirname(os.path.abspath(__file__))
    #Indica donde se va a crear la carpeta pokedex
    pokedex_carpeta = os.path.join(programa_carpeta, r'pokedex')
    
    try: #Intenta crear la carpeta pokedex en caso de que no exista la carpeta
        os.makedirs(pokedex_carpeta)
    except FileExistsError: #Si existe, el programa continua
        pass

    json_nombre = save_data["name"]+".json" #Coloca como nombre del archivo JSON el pokemon que se ha solicitado
    json_ubicacion = os.path.join(programa_carpeta+"/pokedex", json_nombre) #Indica la ubicacion donde se va a guardar el archivo
    
    try: #Intentara abrir la ubicacion del archivo para crearlo o sobreescribirlo si es que ya existe
        with open(json_ubicacion, 'w') as f:
            json.dump(save_data, f, indent=4) #Registra toda la informacion del pokemon solicitado en el archivo JSON
        print("Datos del pokemon guardados localmente")
    except IOError as e: #En caso de algun error imprime un mensaje
        print(f"Error writing JSON file: {e}")

def imprimir_datos():
    #Muestra una imagen del pokemon (La imagen solo se puede ver en entornos especificos)
    Image(url=save_data["image"])

    #Imprime la URL de la imagen del pokemon junto con sus estadisicas
    print("Imagen del pokemon: "+str(save_data["image"])+
    "\n-----Estadisticas del pokemon-----\nPeso: "+str(save_data["weight"])+" kg \nTamaño: "+str(save_data["height"])+" m"+
    "\n-----Movimientos del pokemon-----")

    #Por cada movimiento, habilidad y tipo de pokemon los empezara a imprimir en la consola
    for value in save_data["moves"]: #Movimientos
        print(value)
    print("-----Habilidades del pokemon-----")
    for value in save_data["abilities"]: #Habilidades
        print(value)
    print("-----Tipos del pokemon-----")
    for value in save_data["types"]: #Tipos
        print(value)

#Aqui comienza el programa
while check is False: #El ciclo while es para volver a solicitar al usuario un pokemon en caso de que el anterior no se haya encontrado en la API
    save_data["name"] = input("Escribe un pokemon: ") #Solicita el nombre de un pokemon
    check = pokemon_check() #Comprueba si el pokemon existe
    if check is True: #Si existe, este ciclo while termina
        break
