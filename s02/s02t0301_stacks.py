#Importar el elemento Nodo
from s02t0201_linked_list import Node

#Empezar la definición de Stack
class Stack:
    #Constructor
    def __init__(self):
        self.top = None
        self.size = 0

    #Verifica si esta vacia
    #Si el stack esta vacio debe retornar
    #verdadero
    def is_empty(self):
        return self.top is None

    #Método Push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    #Método Pop
    def pop(self):
        #Si esta vacio el stack
        if self.is_empty():
            return None
        #Tomo la referencia de top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    #Peek()
    #La operación peek nos permite
    #inspeccionar el elemento del top
    #sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    #Borrado de la pila
    def clear(self):
        self.top = Node
        self.size = 0

    #Retorna el tamaño de la pila
    def get_size(self):
        return self.size

    #Imprima el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)

#crear una función principal
def main():
    #creo el stack
    book_stack = Stack()
    #Agregar elementos
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las fibras")
    book_stack.push("Pequeño Cerdo Capitalista")
    book_stack.push("Money Coauch")
    book_stack.push("Padre rico padre pobre")

    #Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())
#
if __name__ == "__main__":
    main()