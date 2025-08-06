class Node:
    def __init__(self, data, left, right):
        self.data = data
        self.left = left
        self.right = right


idx = 0


def construct(arr):
    global idx
    if idx == len(arr) or arr[idx] == -1:
        idx = idx + 1
        return None
    node = Node(arr[idx], None, None)
    idx = idx + 1
    node.left = construct(arr)
    node.right = construct(arr)
    return node


def display(node):
    if node:
        s = ""
        s += "." if node.left == None else str(node.left.data)
        s += " <- " + str(node.data) + " -> "
        s += "." if node.right == None else str(node.right.data)
        print(s)
        display(node.left)
        display(node.right)


def transBackFromLeftClonedTree(node):
    if node == None:
        return None

    lnn = transBackFromLeftClonedTree(node.left.left)
    rnn = transBackFromLeftClonedTree(node.right)

    node.left = lnn
    node.right = rnn

    return node


n = int(input())
s = input()
l = list(s.split(" "))
arr = []
for i in range(len(l)):
    if (l[i] == 'n'):
        arr.append(-1)

    elif (l[i] == 'n\r'):
        arr.append(-1)

    else:
        arr.append(int(l[i]))
root = construct(arr)
root = transBackFromLeftClonedTree(root)
display(root)