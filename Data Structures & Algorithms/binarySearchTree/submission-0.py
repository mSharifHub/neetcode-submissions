class Node:
    def __init__(self,key,value):
        self.key = key
        self.val = value
        self.left = None
        self.right = None

class TreeMap:
    
    def __init__(self):
        self.root = None


    def insert(self, key: int, val: int) -> None:
        new_node = Node(key,val)

        if not self.root:
            self.root = new_node
            return
        
        current = self.root

        while True:

            if  key <  current.key:
                if not current.left:
                    current.left = new_node
                    return

                # move left
                current = current.left

            elif key > current.key:
                if not current.right:
                    current.right = new_node
                    return
                # move right
                current = current.right


            else:
                # duplicate key
                current.val = val
                return




    def get(self, key: int) -> int:
        current = self.root

        while current:
            if key < current.key:
                current = current.left

            elif key > current.key:
                current = current.right
            
            else:
                return current.val

        return -1 


    def getMin(self) -> int:
        current = self.root

        if not current:
            return -1

        while current.left:
            current = current.left

        return current.val 


    def getMax(self) -> int:
        current = self.root

        if not current:
            return -1

        while current.right:
            current = current.right
         

        return current.val 

    def find_min_node(self, node: Node) -> Node:
        while node.left:
            node = node.left
        return node

    def remove_helper(self, current, key)-> Node:
        if current is None:
            return None

        
        if key > current.key:
            current.right = self.remove_helper(current.right, key)

        elif key < current.key:
            current.left = self.remove_helper(current.left, key)


        else:

            if current.left == None:
                return current.right

            elif current.right == None:
                return current.left



            else:
                min_node = self.find_min_node(current.right)
                current.key = min_node.key
                current.val = min_node.val

                current.right = self.remove_helper(current.right,min_node.key)

        return current



    def remove(self, key: int) -> None:
        self.root = self.remove_helper(self.root,key)


    def getInorderKeys(self) -> List[int]:
        result = []
        self.inorderTraversal(self.root, result)
        return result



    def inorderTraversal(self,root,result):
        if root:
            self.inorderTraversal(root.left,result)
            result.append(root.key)
            self.inorderTraversal(root.right, result)