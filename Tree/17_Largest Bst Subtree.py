import math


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


class bst:
    def __init__(self):
        self.isbst = False
        self.max = -math.inf
        self.min = math.inf
        self.root = None
        self.size = 0


def Bst(node):
    if node == None:
        bres = bst()
        bres.isbst = True
        bres.max = -math.inf
        bres.min = math.inf
        bres.root = None
        bres.size = 0
        return bres

    l = Bst(node.left)
    r = Bst(node.right)
    ans = bst()
    if (l.isbst == True and r.isbst == True and (l.max <= node.data and r.min >= node.data)):
        ans.isbst = True
    ans.min = min(node.data, min(l.min, r.min))
    ans.max = max(node.data, max(l.max, r.max))

    if ans.isbst == True:
        ans.root = node
        ans.size = l.size + r.size + 1

    elif l.size > r.size:
        ans.root = l.root
        ans.size = l.size

    else:
        ans.root = r.root
        ans.size = r.size

    return ans


n = int(input())
st = input()
arr = [0] * n
arr = list(map(int, st.replace("n", "-1").split(" ")));

ans = bst()
root = construct(arr)
ans = Bst(root)
print(ans.root.data, end="")
print("@", end="")
print(ans.size)