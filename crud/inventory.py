from utils.validations import validation
from data.data import creation_ID,products_list,date,save_data
from tabulate import tabulate

#Funcion registrar producto
def register_product():
    print("... REGISTER PRODUCT ...\n")
    #Preguntar al usuario los datos del producto
    id = creation_ID()
    title = input("Enter product title -> ")
    author = input("Enter author -> ")
    category = input("Enter category -> ")
    price = validation("Enter price -> ")
    stock = validation("Enter quantity -> ")
    #Agregarlo a un diccionario
    products_list.append({
        "id":id,
        "title":title,
        "author":author,
        "category":category,
        "price":price,
        "stock":stock,
        "registration date":date()
    })
    #Guardar en archivo json
    save_data()
    print("\nProduct registered successfully")
#Funcion ver inventario
def check_inventory():
    print("... INVENTORY ...\n")
    #comprobar que si tenga productos el inventario
    if not products_list:
        print("No products in inventory")
    #Se crea una lista para luego agregarla a una tabla de libreria tabulate
    table = []
    for product in products_list:
        table.append([
            product["id"],
            product["title"],
            product["author"],
            product["category"],
            product["price"],
            product["stock"]
        ])
    print(tabulate(table,headers=["ID","TITLE","AUTHOR","CATEGORY","PRICE","STOCK"],tablefmt="fancy_grid"))
#]funcion actualizar inventario
def update_inventory():
    print("... UPDATE INVENTORY ...\n")
    #comprobar que si tenga productos el inventario
    if not products_list:
        print("No products in inventory")
    
    product = validation("Enter product ID to update -> ")

    #Itera en la lista
    for item in products_list:
        if item.get("id") == product:
            print(f"\nPRODUCT\n\nID: {item['id']}\nTitle: {item['title']}\nprice: {item['price']}\nstock: {item['stock']}")
            #Despues de iterar busca la opcion que el usuario esta pidiendo
            option = input("\nYou want to update. Enter option->\n\n- price\n- stock\n\n-> ")
            #Depende de la opcion hace el cambio por el nuevo dato
            if option == "price":
                item["price"] = validation("\nEnter new price -> ")
            elif option == "stock":
                item["stock"] = validation("\nEnter new stock -> ")
                save_data()
            return print(f"\n{option} updated successfully")
    print("Product ID not found")
#funcion eliminar producto
def eliminate_product():
    print("... ELIMINATE PRODUCT ...\n")
    #comprobar que si tenga productos el inventario
    if not products_list:
        print("No products in inventory")

    product = validation("Enter product ID to eliminate -> ")
    #Itera
    for item in products_list:
        #Encontrar el id que el usuario quiere eliminar
        if item.get("id") == product:
            #Se borra todo el producto
            products_list.remove(item)
            print("\nProduct eliminated successfully")
            #se guarda en el archivo json
            save_data()
            return
    print("Product ID not found")