class Node:
    def __init__(self, value):
        self.left = None
        self.right = None
        self.value = value


def insert(value, root=None):
    if root == None:
        return Node(value)
    if value > root.value:
        root.right = insert(value, root.right)
    if value < root.value:
        root.left = insert(value, root.left)
    return root


def preOrder(root):
    if root is None:
        return
    print(root.value, end=" ")
    preOrder(root.left)
    preOrder(root.right)


def inOrder(root):
    if root is None:
        return
    inOrder(root.left)
    print(root.value, end=" ")
    inOrder(root.right)


def postOrder(root):
    if root is None:
        return
    postOrder(root.left)
    postOrder(root.right)
    print(root.value, end=" ")


def delete(value, root):
        
    if root == None:
       return root
    elif value > root.value:
        root.right = delete(value, root.right)
    elif value < root.value:
        root.left =  delete(value, root.left)
    else :
        if root.left == None:
            return root.right
        if root.right == None:
            return root.left
        else :
            suss = root.right
            while(suss != None and suss.left != None):
                suss = suss.left
            root.value = suss.value
            root.right =  delete(suss.value ,root.right)
            
            
    return root


root = insert(50)
root = insert(30, root)
root = insert(70, root)
root = insert(20, root)
root = insert(40, root)
root = insert(35, root)
root = insert(25, root)
root = insert(15, root)

print("\nPreorder : " , end=" ")
preOrder(root)
print("\nInorder : ", end=" ")
inOrder(root)
print("\nPostorder : ",end=" ")
postOrder(root)


root = delete(50,root)

print("\nPreorder : " , end=" ")
preOrder(root)
print("\nInorder : ", end=" ")
inOrder(root)
print("\nPostorder : ",end=" ")
postOrder(root)
