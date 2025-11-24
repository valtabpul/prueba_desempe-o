import json
import tabulate
from data.data import sales

file = "file_reports.json"
#funcion top 3 de los productos mas vendidos
def top3_product():
    print("... TOP 3 PRODUCT ...\n")
    if not sales:
        print("\nNo sales recorded")
        return
    
    count = {}
    #itera en la lista
    for p in sales:
        product = p["product"]
        quantity = p["quantity"]
        count[product]=count.get(product,0)+quantity
    #Se usa lambda para una mini funcion mas especifica
    top3 = sorted(count.items(),key=lambda x:x[1],reverse=True)[:3]

    table=[]

    for product,cant in top3:
        table.append([product,cant])

    print(tabulate.tabulate(table,headers=["PRODUCT","QUANTITY SOLD"],tablefmt="fancy_grid"))
#Funcion ventas totales agrupadas por autores
def author_sales():
    print("... SALES BY AUTHOR ...")
    if not sales:
        print("No sales recorded")
        return
    
    count = {}
    
    for p in sales:
        author = p.get("author", "Desconocida")
        quantity = p.get("quantity", 0)
        count[author] = count.get(author, 0) + quantity

    # Ordenamos de mayor a menor cantidad vendida
    authorSales = sorted(count.items(), key=lambda x: x[1], reverse=True)

    table = []
    for author, quantity in authorSales:
        table.append([author, quantity])

    print(tabulate.tabulate(table,headers=["AUTHOR", "QUANTITY SOLD"],tablefmt="fancy_grid"))