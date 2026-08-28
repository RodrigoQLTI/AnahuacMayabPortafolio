#programa para leer a través de datos de una bandeja de entrada de correo y 
#cuando encuentres una línea que comience con “From”, dividir la línea en palabras utilizando 
# la función split

nombre_archivo= (input("Ingrese el nombre del archivo: ") )

archivo=open(nombre_archivo)
contador=0
for linea in archivo:
    if linea.startswith("From "):
        palabras=linea.split()
        print(palabras[1])
        contador=contador+1
    