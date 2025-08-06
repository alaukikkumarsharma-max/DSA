import queue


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
    while (len(st) > 0):
        top = st[-1]
        if top.state == 1:
            idx += 1
            top.state += 1
            if (arr[idx] != -1):
                top.node.left = Node(arr[idx], None, None)
                lp = Pair(top.node.left, 1)
                st.append(lp)
            else:
                top.node.left = None
        elif top.state == 2:
            idx += 1
            st[-1].state += 1
            if (arr[idx] != -1):
                top.node.right = Node(arr[idx], None, None)
                rp = Pair(top.node.right, 1)
                st.append(rp)
            else:
                top.node.right = None
        else:
            st.pop()

    return root


def nodeToRootPath(node, data):
    if node == None:
        return []
    ans = []
    if (node.data == data):
        ans.append(node)
        return ans
    left = nodeToRootPath(node.left, data)
    if len(left) > 0:
        left.append(node)
        return left
    right = nodeToRootPath(node.right, data)
    if len(right) > 0:
        right.append(node)
        return right
    return []

def printKLevelDown(node, k, block):
    if node == None or k<0:
        return
    if node == block:
        return
    if k == 0:
        print(node.data)
        return
    printKLevelDown(node.left, k - 1, block)
    printKLevelDown(node.right, k - 1, block)

def printKNodesFar(node, data, k):
    path=nodeToRootPath(node, data)
    for i in range(len(path)):
        printKLevelDown(path[i], k-i,None if i==0 else path[i-1])

n = int(input())
st = input()
arr = list(map(int, st.replace("n", "-1").split(" ")));
data = int(input())
k=int(input())
root = construct(arr)
printKNodesFar(root, data, k)