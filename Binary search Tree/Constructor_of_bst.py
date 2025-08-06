class Node:
    def __init__(self,data,left,right,):
        self.data=data
        self.left=left
        self.right=right

def display(node):
    if node:
        s =""
        s +="," if node.left == None else str(node.left.data)
        s +=" <- " + str(node.data) + " -> "
        s += "," if node.right == None else str(node.right.data)
        print(s)
        display(node.left)
        display(node.right)

def constructor(arr,lo,hi):
    if lo>hi:
        return None
    m=(lo+hi)//2
    data=arr[m]
    l=constructor(arr,lo,m-1)
    r=constructor(arr,m+1,hi)
    node=Node(data,l,r)
    return node

n=int(input())
arr=list(map(int,input().split()))
hi=len(arr)-1
root = constructor(arr,0,hi)
display(root)