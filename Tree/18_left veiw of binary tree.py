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

def Leftveiw(node):
    if node==None:
        return
    ans=[]
    q=[]
    q.append(node)
    while len(q)>0:
        count=len(q)
        ans.append(q[0].data)
        for i in range(count):
            node=q.pop(0)
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
    return ans

n = int(input())
st = input()
arr = list(map(int, st.replace("n", "-1").split(" ")));
root=construct(arr)
result=Leftveiw(root)
print(result)

#17N1N9N2N11N16N8N5N3N10N13N5N13N7N10N4N7N2N12N16