class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None


class ListaEnlazadaDoble:
    def __init__(self):
        self.cabeza = None


# Insertar al inicio
    def insertar_inicio(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is not None:
            self.cabeza.anterior = nuevo
            nuevo.siguiente = self.cabeza
        self.cabeza = nuevo


# Insertar al final
    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo
            nuevo.anterior = actual


# Insertar en posición
    def insertar_posicion(self, dato, pos):
        if pos == 1:
            self.insertar_inicio(dato)
            return

        nuevo = Nodo(dato)
        actual = self.cabeza
        contador = 1

        while actual and contador < pos-1:
            actual = actual.siguiente
            contador += 1

        if actual is None:
            print("Posición inválida")
        else:
            nuevo.siguiente = actual.siguiente
            if actual.siguiente:
                actual.siguiente.anterior = nuevo
            actual.siguiente = nuevo
            nuevo.anterior = actual


# Insertar después de un elemento
    def insertar_despues(self, dato, buscado):
        actual = self.cabeza

        while actual:
            if actual.dato == buscado:

                nuevo = Nodo(dato)
                nuevo.siguiente = actual.siguiente
                nuevo.anterior = actual

                if actual.siguiente:
                    actual.siguiente.anterior = nuevo

                actual.siguiente = nuevo
                return

            actual = actual.siguiente

        print("Elemento no encontrado")


# Eliminar nodo
    def eliminar(self, dato):

        actual = self.cabeza

        while actual:

            if actual.dato == dato:

                if actual.anterior:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente:
                    actual.siguiente.anterior = actual.anterior

                return

            actual = actual.siguiente

        print("Elemento no encontrado")


# Mostrar lista normal
    def mostrar(self):

        actual = self.cabeza

        while actual:
            print(actual.dato, end="-->")
            actual = actual.siguiente

        print()


# Mostrar lista inversa
    def mostrar_inverso(self):

        actual = self.cabeza

        if actual is None:
            return

        while actual.siguiente:
            actual = actual.siguiente

        while actual:
            print(actual.dato, end="<--")
            actual = actual.anterior

        print()


# Modificar posición
    def modificar(self, pos, nuevo_dato):

        actual = self.cabeza
        contador = 1

        while actual:

            if contador == pos:
                actual.dato = nuevo_dato
                return

            actual = actual.siguiente
            contador += 1

        print("Posición no encontrada")


# Suma de nodos
    def suma(self):

        actual = self.cabeza
        total = 0

        while actual:
            total += actual.dato
            actual = actual.siguiente

        return total


# Ordenar menor a mayor
    def ordenar_asc(self):

        actual = self.cabeza

        while actual:

            siguiente = actual.siguiente

            while siguiente:

                if actual.dato > siguiente.dato:
                    actual.dato, siguiente.dato = siguiente.dato, actual.dato

                siguiente = siguiente.siguiente

            actual = actual.siguiente


# Ordenar mayor a menor
    def ordenar_desc(self):

        actual = self.cabeza

        while actual:

            siguiente = actual.siguiente

            while siguiente:

                if actual.dato < siguiente.dato:
                    actual.dato, siguiente.dato = siguiente.dato, actual.dato

                siguiente = siguiente.siguiente

            actual = actual.siguiente



lista = ListaEnlazadaDoble()

lista.insertar_final(1)
lista.insertar_final(10)
lista.insertar_final(5)
lista.insertar_final(20)

print("Lista normal:")
lista.mostrar()

print("Lista inversa:")
lista.mostrar_inverso()

lista.insertar_despues(15,10)
print("Después de insertar 15 tras 10:")
lista.mostrar()

lista.insertar_posicion(99,2)
print("Después de insertar 99 en posición 2:")
lista.mostrar()

lista.eliminar(5)
print("Después de eliminar 5:")
lista.mostrar()

lista.modificar(1,50)
print("Después de modificar posición 1 a 50:")
lista.mostrar()

lista.ordenar_asc()
print("Lista ordenada ascendente:")
lista.mostrar()

lista.ordenar_desc()
print("Lista ordenada descendente:")
lista.mostrar()

print("Suma de todos los datos:", lista.suma())