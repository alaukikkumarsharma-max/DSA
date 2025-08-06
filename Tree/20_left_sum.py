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

def Leftveiw(node,k):
    if node==None:
        return 0
    t  s=0
    if node.left == None:
        ts += node.data
    ls=Leftveiw(node.left,k)
    rs=Leftveiw(node.right, k)
    if ls == None:
        ts += node.data
    else:
        ts += ls

    if ts>k:
        print(ts)




k = int(input())
s = input()
l = list(s.split(" "))
arr = []
for i in range(len(l)) :
    if (l[i] == 'n'):
        arr.append(-1)

    elif(l[i] == 'n\r'):
        arr.append(-1)

    else:
        arr.append(int(l[i]))
root=construct(arr)
result=Leftveiw(root,k)
print(result)