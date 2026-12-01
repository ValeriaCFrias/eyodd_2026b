#Clase despues de la clase de generators
class Node:
    def __init__(self, data=None): # Instacia
            self.data = data
            self.next = None
    def iter(self):
        current = self
        while current: 
            value = current.data
            current = current.next
            yield value 

#Creando una funcion principal
def main ():
    #Textear nuestra clase nodo
    node_01 = Node("eggs")      
    node_02 = Node("ham")
    node_03 = Node("bacon")

    print (" NODES ")
    print (f"Node 01: D: {node_01.data} - N: {node_01.next}")
    print (f"Node 02: D: {node_02.data} - N: {node_02.next}")
    print (f"Node 03: D: {node_03.data} - N: {node_03.next}")

    # Enlazando los nodos 
    node_01.next = node_02
    node_02.next = node_03

    print (" NODES ENLAZANDO ")
    print (f"Node 01: D: {node_01.data} - N: {node_01.next}")
    print (f"Node 02: D: {node_02.data} - N: {node_02.next}")
    print (f"Node 03: D: {node_03.data} - N: {node_03.next}")

    # List Treversal (Recorrido de la lista)
    current = node_01 #Nodo actuall
    while current:
        print (current.data, end = "->")
        current = current.next
    print (" ")

    for node_value in node_01.iter():
        print (node_value) 

#Invocando a Main
if __name__ == "__main__":
    main()#Clase despues de la clase de generators
class Node:
    def __init__(self, data=None): # Instacia
            self.data = data
            self.next = None
    def iter(self):
        current = self
        while current: 
            value = current.data
            current = current.next
            yield value 

#Creando una funcion principal
def main ():
    #Textear nuestra clase nodo
    node_01 = Node("eggs")      
    node_02 = Node("ham")
    node_03 = Node("bacon")

    print (" NODES ")
    print (f"Node 01: D: {node_01.data} - N: {node_01.next}")
    print (f"Node 02: D: {node_02.data} - N: {node_02.next}")
    print (f"Node 03: D: {node_03.data} - N: {node_03.next}")

    # Enlazando los nodos 
    node_01.next = node_02
    node_02.next = node_03

    print (" NODES ENLAZANDO ")
    print (f"Node 01: D: {node_01.data} - N: {node_01.next}")
    print (f"Node 02: D: {node_02.data} - N: {node_02.next}")
    print (f"Node 03: D: {node_03.data} - N: {node_03.next}")

    # List Treversal (Recorrido de la lista)
    current = node_01 #Nodo actuall
    while current:
        print (current.data, end = "->")
        current = current.next
    print (" ")

    for node_value in node_01.iter():
        print (node_value) 

#Invocando a Main
if __name__ == "__main__":
    main()