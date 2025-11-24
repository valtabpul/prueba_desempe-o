from crud.inventory import register_product,check_inventory,update_inventory,eliminate_product
from crud.sales import register_sale,consult_sales
from crud.reports import top3_product,author_sales

#Funcion para el menu
def menu():
    #Siempre verdadero para que siga ejecutandose hasta seleccionar 0
    while True:
        print("..."*20)
        print("\n... INVENTORY MENU ...\n")
        print("""
        Options:
        1.Register product
        2.check inventory
        3.Update inventory
        4.Eliminate product
        5.Register sale
        6.Consult sales
        7.Top 3 best-selling products
        8.sales by author
        9.Exit
    """)
        #Ingresar opcion
        option = input("Enter option -> ")
        print("..."*20+"\n")

        match option:
            case "1":
                register_product()
            case "2":
                check_inventory()
            case "3":
                update_inventory()
            case "4":
                eliminate_product()
            case "5":
                register_sale()
            case "6":
                consult_sales()
            case "7":
                top3_product()
            case "8":
                author_sales()
            case "9":
                break
            #Si escoge un numero que no este en las opciones, imprime incorrecto
            case _:
                print("Invalid option, please try again.")
                                                                                                                                   
            