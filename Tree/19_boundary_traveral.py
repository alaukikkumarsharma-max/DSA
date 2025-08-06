class Node:
    def __init__(self, data, left, right):
        self.data = data
        self.left = None
        self.right = None


class Pair:
    def __init__(self, node, state):
        self.node = node
        self.state = state


def construct(arr):
    root = Node(arr[0], None, None)
    rtp = Pair(root, 1)
    st = []
    st.append(rtp)
    idx = 0
    n = len(arr)
    while (len(st) > 0):
        top = st[-1]
        if top.state == 1:
            if (arr[idx] != -1):
                top.node.left = Node(arr[idx], None, None)
                lp = Pair(top.node.left, 1)
                st.append(lp)
            else:
                top.node.left = None
            idx += 1
            top.state += 1
        elif top.state == 2:
            if (arr[idx] != -1):
                top.node.right = Node(arr[idx], None, None)
                rp = Pair(top.node.right, 1)
                st.append(rp)
            else:
                top.node.right = None
            idx += 1
            st[-1].state += 1
        else:
            st.pop()

    return root
def printBoundaryView(root):
    mylist = []
    def leftBoundaryViews(root):
        if root == None:
            return
        if root.left == None and root.right == None:
            return
        mylist.append(root.data)
        if root.left == None:
            leftBoundaryViews(root.right)
        leftBoundaryViews(root.left)

    def leafBoundaryViews(root):
        if root == None:
            return
        if root.left == None and root.right == None:
            mylist.append(root.data)

        leafBoundaryViews(root.left)
        leafBoundaryViews(root.right)

    def rightBoundaryViews(root):
        if root == None:
            return
        if root.left == None and root.right == None:
            return

        if root.right == None:
            rightBoundaryViews(root.left)
        rightBoundaryViews(root.right)
        mylist.append(root.data)

    leftBoundaryViews(root)
    leafBoundaryViews(root)
    rightBoundaryViews(root.right)
    return mylist

# n = int(input())
s = input()
l = list(s.split(" "))
arr = []
for i in range(len(l)) :
    if (l[i] == 'N'):
        arr.append(-1)

    elif(l[i] == 'N\r'):
        arr.append(-1)

    else:
        arr.append(int(l[i]))
root=construct(arr)
result=printBoundaryView(root)
print(result)