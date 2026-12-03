from trees.Tree import Tree

"""
z kazdym wierzcholekiem zwizany jest wspolczynnik wywazenia -1, 0, 1
procedury przegladania i wyszukiwania podobne do zwyklego bst
operacja rotacji
adelson-velskii-landis tree - drzewo AVL


bf(x) = height(left(x)) - height(right(x))
"""
class AVLTree(Tree):
    def __init__(self, value: int | None = None):
        super().__init__(value)
        self.height = 1 if value is not None else 0
    
    def get_height(self, node):
        return node.height if node is not None else 0

    def update_height(self):
        self.height = 1 + max(self.get_height(self.left), self.get_height(self.right))

    def balance_factor(self):
        return self.get_height(self.left) - self.get_height(self.right)
    

    def rotate_right(self):
        y = self.left
        B = y.right
        y.right = self
        self.left = B
        self.update_height()
        y.update_height()
        return y
    
    def rotate_left(self):
        y = self.right
        B = y.left
        y.left = self
        self.right = B
        self.update_height()
        y.update_height()
        return y
    

    def balance(self):
        bf = self.balance_factor()

        if bf > 1: # left heavy
            if self.left.balance_factor() < 0:
                self.left = self.left.rotate_left()
            return self.rotate_right()
        
        if bf < -1: # right heavy
            if self.right.balance_factor() > 0:
                self.right = self.right.rotate_right()
            return self.rotate_left()
        
        return self
    
    def insert(self, val: int):
        if val is None:
            return self
        
        if self.value is None:
            self.value = val
            self.height = 1
            return self
        
        if val < self.value:
            if self.left is None:
                self.left = AVLTree(val)
            else:
                self.left = self.left.insert(val)
        elif val > self.value:
            if self.right is None:
                self.right = AVLTree(val)
            else:
                self.right = self.right.insert(val)
        else:
            return self
        
        self.update_height()
        return self.balance()

    

if __name__ == "__main__":
    tree = AVLTree()

    for val in [1, 2, 3, 4, 5, 6, 7]:
        tree = tree.insert(val)

    tree.visualize()