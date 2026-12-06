class Node():
    def __init__(self,value):
         self.value = value
         self.next = None

class Queue():
    def __init__(self):
        self.head = None
        self.tail = None
    def enqueue(self,value):
        if self.head == None:
            self.head = Node(value)
            self.tail = Node(value)
            return
        current_node = self.head
        while current_node.next!= None:
            current_node = current_node.next
        current_node.next = Node(value)
        self.tail = Node(value)
        return
    def dequeue(self):
        if self.head == None:
            print("No node to dequeue")
            return
        self.head = self.head.next
        return
    def peek(self):
        if self.head == None:
            print("No node to peek")
            return
        print(self.head.value)
        return
    def clear(self):
         if self.head == None:
            print("No node to clear")
            return
         self.head = None
         self.tail = None




        
    
        

    