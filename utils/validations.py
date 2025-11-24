#Funcion para validar numeros positivos
def validation(data):
    data = input(data)
    #Verifica que si sea numero y no caracter
    while not data.isnumeric() or int(data) <= 0:
        print("\nInvalid. Enter a valid number.")
        data = input(data)
    return int(data)