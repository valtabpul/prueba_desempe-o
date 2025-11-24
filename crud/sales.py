from tabulate import tabulate
from data.data import products_list, sales, date,save_data
from utils.validations import validation

#Funcion registrar venta
def register_sale():
    print("... REGISTER SALE ...\n")

    sold_product=input("Enter product title -> ")
    #Itera en la lista
    for item in products_list:
        if item.get("title") == sold_product:
            #Imprime la cantidad dependiendo del producto que selecciono
            print(f"\nQuantity = {item['stock']}")
            quantity = validation("\nEnter quantity to sell -> ")
            #Valida que no se pasa de la cantidad que existe
            if quantity > item["stock"]:
                print("Insufficient stock")
                return
            #Operacion para el total de la venta
            total_sale = item["price"] * quantity
            item["stock"] -= quantity
            client_name = input("Enter client name -> ")

            sales.append({
                "client": client_name,"product": sold_product,"author":item["author"],"quantity": quantity,"total": total_sale,"date": date()
            })
            save_data()
            return
    print("Product not found")
#Funcion consultar ventas
def consult_sales():
    print("... CONSULT SALES ...\n")
    if not sales:
        print("\nNo sales")
    
    table = []

    for item in sales:
        table.append([
            item["client"],
            item["product"],
            item["author"],
            item["quantity"],
            item["total"],
            date()
        ])
    print(tabulate(table,headers=["CLIENT","PRODUCT","AUTHOR","QUANTITY","TOTAL","REGISTER DATE"],tablefmt="fancy_grid"))