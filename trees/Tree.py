
from graphviz import Digraph


class Tree:
    def __init__(self, value: int | None = None):
        self.value = value
        self.left = None
        self.right = None

    def insert(self, val: int):
        if val is None:
            return
        
        if self.value is None:
            self.value = val
            return
        
        if val < self.value:
            if self.left is None:
                self.left = Tree(val)
            else:
                self.left.insert(val)
        else:
            if self.right is None:
                self.right = Tree(val)
            else:
                self.right.insert(val)




    def __repr__(self):
        return (
            f"TreeNode{{val: {self.value}, "
            f"left: {self.left!r}, "
            f"right: {self.right!r}}}"
        )


    def visualize(self):
        dot = Digraph()

        def traverse(node):
            if node is None or node.value is None:
                return

            node_id = str(id(node))
            dot.node(node_id, str(node.value))

            if node.left:
                dot.edge(node_id, str(id(node.left)), label="L")
                traverse(node.left)

            if node.right:
                dot.edge(node_id, str(id(node.right)), label="R")
                traverse(node.right)

        traverse(self)

        dot.render("tree", format="png", view=True, cleanup=True)
    
def inorder(node):
    if node is None: return

    inorder(node.left)
    print(node.value, end =" ")
    inorder(node.right)


def search(node: Tree | None, val: int):
    if node is None or node.value == val:
        return node
    if val < node.value:
        return search(node.left, val)
    return search(node.right, val)

def search_iterative(node: Tree | None, val: int):

    while node is not None and node.value != val:
        if val < node.value:
            node = node.left
        else:
            node = node.right
    return node


if __name__ == "__main__":
    tree = Tree()
    tree.insert(5)
    tree.insert(3)
    tree.insert(7)
    tree.insert(2)
    tree.insert(4)
    tree.insert(6)
    tree.insert(8)
    # tree.visualize()
    
    # inorder(tree)
    # print(search(tree, 5))