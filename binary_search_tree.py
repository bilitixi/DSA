class Node:
    def _init_(self,value):
        self.value = value
        self.left = None
        self.right = None
class BinarySearchTree:
    def _init_(self,value):
        self.root = Node(value)
    def insert(self,value,root):
       
        if self.root is None:
            self.root = Node(value)
            return
        currentNode = root
        if currentNode.value == value:
            print("Cannot Insert")
            return
        if currentNode.value< value:
            if currentNode.right is not None:
                nextNode = currentNode.right
                self.insert(value,nextNode)
            else:
                currentNode.right = Node(value)
                return
        if currentNode.value> value:
            if currentNode.left is not None:
                nextNode = currentNode.left
                self.insert(value,nextNode)
            else:
                currentNode.left = Node(value)
                return
    def search(self,value,root):
        found=False
        if self.root is None:
            print("No values to find")
            return False
        currentNode = root
        if currentNode is not None:
            if currentNode.value == value:
                found = True
                return found
            if currentNode.value < value:
                found = self.search(value,currentNode.right)
            if currentNode.value > value:
                found = self.search(value,currentNode.left)
        return found
    def delete(self,value,root):
        if root is None:
            return
        if root.value < value:
            root.right = self.delete(value,root.right)
        elif root.value > value:
            root.left = self.delete(value,root.left)
        else:
            deleteNode = root
            if deleteNode.right is None:
                root = root.left
                return root
            if deleteNode.left is None:
                root = root.right
                return root
            successorNode = root.left
            while successorNode.right is not None:
                successorNode = successorNode.right
            successorNode.value, deleteNode.value = deleteNode.value , successorNode.value
            root.left = self.delete(successorNode.value,root.left)
        return root
            

           
                


        

        
        
            

            



            

        



        

    


        
                
                

            
            
            

            
            


        
        
       

         
        
        
    




