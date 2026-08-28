#P1A4 Ejercicio 4 

lista= []

archivo = open("romeo.txt")

for linea in archivo:
    palabras = linea.split()

    for palabra in palabras:
        if palabra not in lista:
            lista.append(palabra)

lista.sort()
print(lista)