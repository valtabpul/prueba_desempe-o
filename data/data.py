import json
from datetime import datetime
import os

#Nombre del archivo json
name_file = "file.json"

#Funcion fecha automaticamente
def date():
    date = datetime.now().strftime("%d/%m/%y")
    return date
#lista de los productos pre cargados
products_list = [
    {"id":1,"title":"run","author":"valerie","category":"mystery","price":10000,"stock":10,"registration date":date()},
    {"id":2,"title":"i love you","author":"sebastian","category":"romance","price":15000,"stock":15,"registration date":date()},
    {"id":3,"title":"break","author":"angela","category":"melancholy","price":40000,"stock":20,"registration date":date()},
    {"id":4,"title":"crying woman","author":"carlos","category":"mystery","price":20000,"stock":5,"registration date":date()},
    {"id":5,"title":"the kitchen","author":"luis","category":"recets","price":30000,"stock":12,"registration date":date()},
]
#lista de las ventas
sales = []

#Funcion guardar en archivo json
def save_data():
    #Obtener lista productos y ventas
    data = {"products_list":products_list,"sales":sales}

    #Trata de crear el archivo
    try:
        with open(name_file,"w",encoding="utf-8") as file:
            json.dump(data,file,indent=4,ensure_ascii=False)
        print("\nData successfully saved")
    except:
        print("\nError saving data")
#Funcion cargar archivo
def load_data():
    #Poderlas llamar cuando sea necesario fuera de la funcion
    global products_list
    global sales

    if not os.path.exists(name_file):
        return
    #Trata de leer archivo
    try:
        with open(name_file,"r",encoding="utf-8") as file:
            data = json.load(file)
            #Limpia antes de cargar
            products_list.clear()
            sales.clear()

            products_list.extend(data.get("products_list",[]))
            sales.extend(data.get("sales",[]))
            print("\nData successfully loaded")
    except:
        print("\nError loading data")
#Funcion de id automaticamente
def creation_ID():
    if not products_list:
        return 1
    try:
        id_older = max(p.get("id",0) for p in products_list)
        return id_older + 1
    except:
        return len(products_list)+1