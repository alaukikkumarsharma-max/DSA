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


def size(node):
    if node == None:
        return 0
    ls = size(node.left)
    rs = size(node.right)
    ts = ls + rs + 1
    return ts


def add(node):
    if node == None:
        return 0
    lsm = add(node.left)
    rsm = add(node.right)
    tsm = lsm + rsm + node.data
    return tsm


def maximum(node):
    import math
    if node == None:
        return -math.inf

    lsm = maximum(node.left)
    rsm = maximum(node.right)
    tsm = max(max(lsm, rsm), node.data)
    return tsm


def height(node):
    if node == None:
        return -1  # for -1 edge ,0 for node

    lh = height(node.left)
    rh = height(node.right)
    th = max(lh, rh) + 1
    return th


n = int(input())
st = input()
arr = list(map(int, st.replace("n", "-1").split(" ")));
root = construct(arr)
print(size(root))
print(add(root))
print(maximum(root))
print(height(root))