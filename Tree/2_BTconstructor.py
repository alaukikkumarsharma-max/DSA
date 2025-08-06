class Node:
    def __init__(self, data, left, right, ):
        self.data = data
        self.left = left
        self.right = right

def display(node):
    if node:
        s =""
        s +="," if node.left == None else str(node.left.data)
        s +=" <- " + str(node.data) + " -> "
        s += "," if node.right == None else str(node.right.data)
        print(s)
        display(node.left)
        display(node.right)

class pair:
    def __init__(self,node,state):
        self.node=node
        self.state=state


def constructor(arr):
    root=Node(arr[0],None,None)
    rtp=pair(root,1)
    st=[]
    st.append(rtp)
    ind=0
    while len(st)>0:
        top=st[-1]
        if top.state==1:
            ind+=1
            top.state+=1
            if arr[ind]!=-1:
                top.node.left=Node(arr[ind],None,None)
                lp=pair(top.node.left,1)
                st.append(lp)
            else:
                top.node.left=None
        elif top.state==2:
            ind+=1
            top.state+=1
            if arr[ind]!=-1:
                top.node.right=Node(arr[ind],None,None)
                lp=pair(top.node.right,1)
                st.append(lp)
            else:
                top.node.right=None

        else:
            st.pop()

    return root

n=int(input())
st=input()
arr=list(map(int,st.replace("N","-1").split()))
root = constructor(arr)
display(root)

#11
#52 25 12 N N 37 30 N N N 75 62 N 70 N N 87 N N