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


def height(node):
    if (node == None):
        return -1

    ans = max(height(node.left), height(node.right)) + 1
    return ans


# def diameter(node):
#     if node == None:
#         return 0
#
#     ld = diameter(node.left)
#     rd = diameter(node.right)
#
#     hi = height(node.left) + height(node.right) + 2
#
#     dia = max(hi, max(ld, rd))
#     return dia
class diapair:
    def __init__(self):
        self.ht=0
        self.dia=0
def diameter(node):
    if node == None:
        bp = diapair();
        bp.ht = -1
        bp.dia = 0
        return bp

    ls=diameter(node.left)
    rs=diameter(node.right)
    mp=diapair()

    mp.ht = max(ls.ht, rs.ht) + 1
    mp.dia = max(ls.ht + rs.ht + 2,max(ls.dia, rs.dia))
    return mp

n = int(input())
st = input()
arr = [0] * n
arr = list(map(int, st.replace("n", "-1").split(" ")))

root = construct(arr)
r = diameter(root)
print(r.dia)