class Node:
    def _init_(self,value):
        self.value = value
        self.left = None
        self.right = None
class minHeap:
    def __init__(self,value):
        self.root = Node(value)
    
    def search_parrent(self,root,parent,target):
        parent=parent    
        if root is None:
            return
        if root is target:
            return parent
        parent = self.search_parrent(root.left,root,target)
        if parent is None:
           parent = self.search_parrent(root.right,root,target)
        return parent
      
        
    def heapup(self,currentNode,parent):
        if currentNode is None:
            return
        if parent is not None:
            if parent.value > currentNode.value:
                parent.value, currentNode.value = currentNode.value, parent.value
                parent_parent = self.search_parrent(self.root,None,parent)
                self.heapup(parent,parent_parent)
    def heapdown(self,root):
           if root is None:
               return 
           smallest_node = root
           if root.left is not None:
               if root.left.value < smallest_node.value:
                   smallest_node = root.left
           if root.right is not None:        
               if root.right.value < smallest_node.value:
                   smallest_node = root.right
           if smallest_node is not root: 
              smallest_node.value, root.value = root.value, smallest_node.value
              self.heapdown(smallest_node)
           return root
    def heapify(self):
        if self.root is None:
            return
        queue = []
        nodes = []
        queue.append(self.root)
        while queue:
            currentNode = queue.pop(0)
            if currentNode.left is not None or currentNode.right is not None:
                nodes.append(currentNode)
            if currentNode.left is not None:
                queue.append(currentNode.left)
            if currentNode.right is not None:
                queue.append(currentNode.right)
        while nodes:
            selected_node = nodes.pop()
            self.heapdown(selected_node)
        return
    


        
        


        

    
        


        
