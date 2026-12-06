class Node:
    def __init__(self,value):
        self.value = value
        self.right = None
        self.left = None

class Binary_Tree:
    def __init__(self,value):
        self.root = Node(value)
    def preorder_traverse(self,root):
        if root is not None:
            print(root.value)
            self.preorder_traverse(root.left)
            self.preorder_traverse(root.right)
    def inorder_traverse(self,root):
        if root is not None:
            self.inorder_traverse(root.left)
            print(root.value)
            self.inorder_traverse(root.right)
    def post_order(self,root):
        if root is not None:
             self.inorder_traverse(root.left)
             self.inorder_traverse(root.right)
             print(root.value)
    def insert(self,value):
        if self.root is None:
            self.root = Node(value)
            return
        queue = []
        queue.append(self.root)
        while queue:
            current_node = queue.pop(0)
            if current_node.left is not None:
                queue.append(current_node.left)
            else:
                current_node.left = Node(value)
                return
            if current_node.right is not None:
                queue.append(current_node.right)
            else: 
                current_node.right = Node(value)
                return
    def remove(self,value):
        if self.root is None:
            print("No node to remove")
            return
        queue = []
        queue.append(self.root)
        parrent = None
        current_node = None
        delete_node = None
        while queue:
            current_node = queue.pop(0)
            if current_node.value == value:
                delete_node = current_node
            if current_node.left is not None:
                queue.append(current_node.left)
                parrent = current_node
            if current_node.right is not None:
                queue.append(current_node.right)
                parrent = current_node
        if delete_node == None:
            print("Cannot find value")
            return
        current_node.value,delete_node.value = delete_node.value, current_node.value
        if parrent is None:
            self.root = None
            return
        elif parrent.left is current_node:
            parrent.left = None
            return
        elif parrent.right is current_node:
            parrent.right = None
            return
        
        return
    def search_a_node(self,value,root):
        valued_found = False
        if root is not None:
            if root.value == value:
                print("Value Found")
                return True
            valued_found = self.search_a_node(value,root.left)
            if valued_found == False: 
                valued_found = self.search_a_node(value,root.right)
        return valued_found
    def count_all_node(self,count,root):
        current_count = count
        if root is not None:
            current_count +=1
            current_count= self.count_all_node(current_count,root.left)
            current_count= self.count_all_node(current_count,root.right)
        return current_count
    def count_all_leaf_nodes(self,count,root):
            current_count = count
         
            if root is not None:
                if root.left is None and root.right is None:
                    current_count+=1

                current_count = self.count_all_leaf_nodes(current_count,root.left)
                current_count = self.count_all_leaf_nodes(current_count,root.right)
            return current_count
    def count_non_leaf_nodes(self,count,root):
                current_count = count
             
                if root is not None:
                    if root.left is not None or root.right is not None:
                        current_count+=1
    
                    current_count = self.count_non_leaf_nodes(current_count,root.left)
                    current_count = self.count_non_leaf_nodes(current_count,root.right)
                return current_count
    def find_smallest_element(self,root,smallest):
        current_smallest = smallest
        if root is not None:
            if root.value < current_smallest:
                current_smallest = root.value
            current_smallest = self.find_smallest_element(root.left,current_smallest)
            current_smallest = self.find_smallest_element(root.right,current_smallest)
        return current_smallest
    def find_largest_element(self,root,largest):
            current_largest = largest
            if root is not None:
                if root.value > current_largest:
                    current_smallest = root.value
                current_largest = self.find_smallest_element(root.left,current_largest)
                current_largest = self.find_smallest_element(root.right,current_largest)
            return current_smallest
    def findParent(self,root,parent,value):
        currentParent = parent
        found = False
        if root is not None:
            if root.value == value:
                found = True
                print(currentParent.value)
                return found
            found = self.findParent(root.left, root, value)
            if found == False:
                found = self.findParent(root.right,root, value)
        return found
    def findChild(self,root,value):
        found = False
        if root is not None:
            if root.value== value:
                if root.left is not None:
                    print(root.left.value)
                if root.right is not None:
                    print(root.right.value)
                return True
            found = self.find_Child(root.left,value)
            if found != True: 
               found = self.find_Child(root.right,value)

        return found
    def findSibling(self,root,value,parent):
        currentParent = parent
        found=False
        if root is not None:
            if root.value == value:
                if currentParent is None:   
                    print("No Parent")
                    return found
                childLeft = parent.left
                childright = parent.right
                if childLeft is not None:
                    if childLeft.value != root.value:
                        found = True
                        print(childLeft.value)
                        return found
                if childright is not None:
                    if childright.value != root.value:
                        found = True
                        print(childright.value)
                        return found
                return False
            found=self.findSibling(root.left,value,root)
            if found == False:
                found =self.findSibling(root.right,value,root)

        return found

                

    
            
    

                

          
    

    
        

        



        
          
            
        
        
    

            
        
    

