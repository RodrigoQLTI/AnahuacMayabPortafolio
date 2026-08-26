class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaCircular:
    def __init__(self):
        self.inicio = None

    def insertar(self, dato):
        nuevo = Nodo(dato)

        # Si la lista está vacía
        if self.inicio is None:
            self.inicio = nuevo
            nuevo.siguiente = self.inicio
            return

        # Buscar el último nodo
        actual = self.inicio

        while actual.siguiente != self.inicio:
            actual = actual.siguiente

        # El último apunta al nuevo
        actual.siguiente = nuevo

        # El nuevo apunta al primero
        nuevo.siguiente = self.inicio

    def mostrar(self):
        if self.inicio is None:
            print("La lista está vacía")
            return

        actual = self.inicio

        while True:
            print(actual.dato)
            actual = actual.siguiente

            if actual == self.inicio:
                break


# Ejemplo
lista = ListaCircular()

lista.insertar(10)
lista.insertar(20)
lista.insertar(30)
lista.insertar(40)

lista.mostrar()