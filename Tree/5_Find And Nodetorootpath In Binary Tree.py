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


path = []


def find(node, data):
    if node == None:
        return False

    if node.data == data:
        path.append(node.data)
        return True

    filc = find(node.left, data)
    if filc:
        path.append(node.data)
        return True

    firc = find(node.right, data)
    if firc:
        path.append(node.data)
        return True

    return False

#   def nodeToRootPath(node, data):
# # write your code here


n = int(input())
st = input()
arr = [0] * n
arr = list(map(int, st.replace("n", "-1").split(" ")));
data = int(input())
ans = []
root = construct(arr)
found = find(root, data)
# ans = nodeToRootPath(root, data)
if (found == True):
    print("true")
    print(path)
else:
    print("false")
    print(path)