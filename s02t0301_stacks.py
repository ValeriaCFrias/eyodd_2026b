#Importsr el elemento nodo
from s02t0203_singly_link_list import Node

#Empezar la definicion de stack
class Stack:
    #constructor
    def __init__(self):
        self.top=None
        self._size=0

    #Verifica si esta vacia
    #Si el stack esta vacio debe retornar verdadero
    def is_empty(self):
        return self._size==0

    #Metodo Push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    #Metodo pop
    def pop(self):
        #si esta vacia el stack
        if self.is_empty():
            return None
        
        #Tomo la referencia del top
        popped_value=self.top.data
        self.top=self.top.next
        self._size-=1
        return popped_value
    
    #peek()
    #La operacion peek nos permite
    #Inspeccionar el elemento top
    #sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data
    
    #Borrando de la pila
    def clear(self):
        self.top=None
        self._size=0

    #Retorna el tamaño de la pila
    def size(self):
        return self._size

    #Imprima el stack
    def print_stack(self):
        current= self.top
        stack_values=[]
        while current:
            stack_values.append(current.data)
            current=current.next
        print(stack_values)

    #Crear una funcion principal
    def main():
        #creo el stack
        book_stack=Stack()
        #Agregar
        book_stack.push("Investor Coach")
        book_stack.push("Vivir de las fibras")
        book_stack.push("Pequeño cerdo capitalista")
        book_stack.push("Money Coach")
        book_stack.push("Padre rico, padre pobre")

        #Orden para leer los libros
        print("Para volverte un maestro")
        print("De las finanzas personales")
        print("Debes de leer los libros en el siguiente orden:")
        while not book_stack.is_empty():
            print(book_stack.pop())
if __name__ == "__main__":
    main()








