class Node:
    def __init__(self, value):
        self.value = value
        self.next =  None
        
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
  
    def add(self, value):
        newNode = Node(value)
        if self.head == None:
            self.head = newNode
            self.tail = newNode
            return
        currentNode = self.head
        while currentNode.next != None:
            if currentNode.value == value:
                print("Value already exist")
                return
            currentNode = currentNode.next

        currentNode.next = newNode
        self.tail = newNode
    def remove(self, value):
        if self.head is None:
            print("No value to remove")
            return

        currentNode = self.head
        previousNode = None

        while currentNode is not None:

            if currentNode.value == value:

                # Removing head
                if previousNode is None:
                    self.head = currentNode.next

                # Removing middle or tail
                else:
                    previousNode.next = currentNode.next

                return

            previousNode = currentNode
            currentNode = currentNode.next

        print("No value to remove")
    def add_end(self,value):
        newNode = Node(value)
        if self.head == None:
            self.head = newNode
            self.tail = newNode
            return
        currentNode = self.head
        previousNode = None
        while currentNode!=None:
            previousNode = currentNode
            currentNode = currentNode.next    
        previousNode.next = newNode
        self.tail = newNode
        return
    def add_front(self,value):
        newNode = Node(self,value)
        if self.head == None:
            self.head = newNode
            self.tail = newNode
            return
        newNode.next = self.head
        self.head = newNode
    def search(self,value):
        if self.head == None:
            print("No values to search")
            return
        currentNode = self.head
        while currentNode!=None:
            if currentNode.value == value:
                print(f"{value} found")
                return
            currentNode = currentNode.next
    def remove_front(self):
        if self.head == None:
            print("No values to remove")
            return
        self.head = self.head.next
    def remove_end(self):
         if self.head == None:
            print("No values to remove")
            return
         # Only one node
         if self.head == self.tail:
            self.head = None
            self.tail = None
            return
         currentNode = self.head
         previousNode = None
         while currentNode.next!=None:
             previousNode = currentNode
             currentNode = currentNode.next
         self.tail = previousNode
         previousNode.next = None

    def get_index(self,index):
        current_index = 0
        current_node = self.head
            
        while current_node != None:
            if current_index == index:
                return current_node.value
            else:
                current_node = current_node.next
                current_index+=1
            
        print("No value")
    def insert(self,index,value):
        current_index = 0
        previous_node = None
        current_node = self.head
        if index == 0:
            self.head = Node(value)
            self.head.next = current_node
            if self.tail is None:
                self.tail = self.head
            return
        while current_node!=None:
            if current_index==index:
                new_node = Node(value)
                new_node.next = current_node
                previous_node.next = new_node
                return
            current_index+=1
            previous_node = current_node
            current_node = current_node.next
        if index == current_index:
            new_node = Node(value)
            self.tail=new_node
            previous_node.next = new_node
            return
            
        
        print("Index out of range")
    def reverse(self):
        previous_node = None
        current_node = self.head
    
        if self.head == None:
            print("No node to reverse")
            return
        self.tail = self.head
        while current_node!=None:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node
        self.head = previous_node

        return
    

            
             
        
            
    
        

        


        




    
            


    
                
            
            
            
                



                
                
        
        
            


            

                


            