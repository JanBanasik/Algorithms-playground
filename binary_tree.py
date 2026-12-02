class Tree:

    def __init__(self, val=None):
        self.val = val
        self.left = None
        self.right = None


    def __repr__(self):
        if self.val is None:
            return "Empty tree"

        lines = [f"● {self.val}"]

        def visualize(node, prefix="", is_last=True, label=""):
            if node is None:
                return

            connector = "└── " if is_last else "├── "
            lines.append(f"{prefix}{connector}{label}{node.val}")

            prefix += "    " if is_last else "│   "

            children = [
                (child, label)
                for child, label in [
                    (node.left, "L: "),
                    (node.right, "R: ")
                ]
                if child is not None
            ]

            for i, (child, label) in enumerate(children):
                visualize(child, prefix, i == len(children) - 1, label)

        if self.left:
            visualize(self.left, "", self.right is None, "L: ")

        if self.right:
            visualize(self.right, "", True, "R: ")

        return "\n".join(lines)

    def insert(self, val):
        if self.val is None:
            self.val = val
            return

        if val < self.val:
            if self.left is None:
                self.left = Tree()
            self.left.insert(val)
        else:
            if self.right is None:
                self.right = Tree()
            self.right.insert(val)


if __name__ == "__main__":
    tree = Tree(5)
    tree.insert(6)
    tree.insert(10)
    for i in range(21, 10, -1):
        tree.insert(i)

    print(tree)