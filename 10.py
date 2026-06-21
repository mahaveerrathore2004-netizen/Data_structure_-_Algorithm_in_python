#Tree

#Binary Search Tree Part-1
"""
class Node:
    def __init__(self, item=None, left=None, right=None):
        self.item = item
        self.left = left
        self.right = right


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = self._insert(self.root, data)

    def _insert(self, root, data):
        if root is None:
            return Node(data)
        if data < root.item:
            root.left = self._insert(root.left, data)
        elif data > root.item:
            root.right = self._insert(root.right, data)
        return root

    def search(self, data):
        return self._search(self.root, data)

    def _search(self, root, data):
        if root is None or root.item == data:
            return root
        if data < root.item:
            return self._search(root.left, data)
        else:
            return self._search(root.right, data)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, root, result):
        if root:
            self._inorder(root.left, result)
            result.append(root.item)
            self._inorder(root.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, root, result):
        if root:
            result.append(root.item)
            self._preorder(root.left, result)
            self._preorder(root.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, root, result):
        if root:
            self._postorder(root.left, result)
            self._postorder(root.right, result)
            result.append(root.item)

if __name__ == "__main__":
    b = BST()
    values = [50, 30, 70, 20, 40, 60, 80]

    for v in values:
        b.insert(v)

    print("Inorder   :", b.inorder())
    print("Preorder  :", b.preorder())
    print("Postorder :", b.postorder())

    key = 40
    found = b.search(key)
    if found:
        print(f"{key} found in BST")
    else:
        print(f"{key} not found in BST")
"""

#BInary Search Tree Part-2     

class Node:
    def __init__(self, item=None, left=None, right=None):
        self.item = item
        self.left = left
        self.right = right

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = self._insert(self.root, data)

    def _insert(self, root, data):
        if root is None:
            return Node(data)
        if data < root.item:
            root.left = self._insert(root.left, data)
        elif data > root.item:
            root.right = self._insert(root.right, data)
        return root

    def search(self, data):
        return self._search(self.root, data)

    def _search(self, root, data):
        if root is None or root.item == data:
            return root
        if data < root.item:
            return self._search(root.left, data)
        else:
            return self._search(root.right, data)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, root, result):
        if root:
            self._inorder(root.left, result)
            result.append(root.item)
            self._inorder(root.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, root, result):
        if root:
            result.append(root.item)
            self._preorder(root.left, result)
            self._preorder(root.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, root, result):
        if root:
            self._postorder(root.left, result)
            self._postorder(root.right, result)
            result.append(root.item)

    def min_value(self, temp):
        current = temp
        while current.left is not None:
            current = current.left
        return current.item

    def max_value(self, temp):
        current = temp
        while current.right is not None:
            current = current.right
        return current.item

    def delete(self, data):
        self.root = self._delete(self.root, data)

    def _delete(self, root, data):
        if root is None:
            return root

        if data < root.item:
            root.left = self._delete(root.left, data)

        elif data > root.item:
            root.right = self._delete(root.right, data)

        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            root.item = self.min_value(root.right)
            root.right = self._delete(root.right, root.item)
        return root

    def size(self):
        return len(self.inorder())


if __name__ == "__main__":
    b = BST()
    for i in [50, 30, 70, 20, 40, 60, 80]:
        b.insert(i)

    print("Inorder:", b.inorder())
    print("Preorder:", b.preorder())
    print("Postorder:", b.postorder())
    print("Search 40:", b.search(40).item if b.search(40) else "Not Found")
    print("Min:", b.min_value(b.root))
    print("Max:", b.max_value(b.root))
    print("Size:", b.size())

    b.delete(50)
    print("After deleting 50:", b.inorder())
