# crear un algoritmo que solicite al usuario ingresar  numeros y que los acumule en una lista hasta que el usuario ingrese  "salir"
# el programa debe mostrar el resultado de la suma de todos los numeros, cuantos se ingresaron el promedio y el maximo:





# Programa en que el usuario ingrese nombres de videos y cantidad de vistas hasta que se ingrese "salir" para terminar. 

# Hacer 3 funciones: 

# Primer funcion para hacer la carga y validar que las vistas esten entre 1000 y 100000. hacer en dos listas apareadas

def cargarEnLista(cantidad_vistas):
    valido = False
    if cantidad_vistas.isdigit():
        cant = int(cantidad_vistas)
        if cant >= 1000 and cant <= 100000:
            valido = True
    return valido



# # Segunda funcion para sacar el promedio y retornar todos los nombres de los videos con sus vistas y la diferencia de cada uno con el valor de promedio.

# def promedioYdiferencia(cantidad_vistas,nombre_video):
#     cargaValida = cargarEnLista(cantidad_vistas)
#     nombreVideos = []
#     diferencia = 0
#     promedio = 0
#     contador = 0

#     pass



# # Tercer funcion para sacar cual es el video que tiene la mayor cantidad de vistas.

# def mayorVistas(): # ver que recibe por parametro

#     pass


# def main():

#     terminar = False
#     while not(terminar):
#         nombre_video = input("Ingresar el nombre del video: ")
#         cantidad_vistas = input("Ingresar la cantidad de vistas que tuvo el video: ")
        
#         if nombre_video == "salir":
#             terminar = True


# lista1 = [0,0,0,0,0,0]                                      # 6 elementos - indices del 0 al 5
# lista2 = []                                                 
# lista3 = []
# long = len(lista1)
# for i in range(0,long):
#     numero = input("ingresar un numero: ")
#     nombre = input("Ingresar nombres: ")  
#                                    # 6 elementos - indices del 0 al 5
#     if not(numero.isdigit()):
#         numero = input("datos incorrectos, ingresar un numero: ")  
#     else:
#         lista2.append(numero)          
    
#     if not(nombre.isalpha()):
#         nombre = input("datos incorrectos, Ingresar nombres: ")   # 6 elementos - indices del 0 al 5
#     else:
#         lista3.append(nombre) 
        





# print(lista1, "<---",len(lista1))
# print(lista2, "<---", len(lista2))
# print(lista3, "<---", len(lista3))



# lista1[3] = lista2[3]                                       #asigna el valor de lo que hay en el indice 3 de la lista2 al indice 3 de la lista1
# lista3.append(variable)                                     #agrega a lista3 el valor de la variable "variable"
