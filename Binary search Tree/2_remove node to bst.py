import sys
import math


class Node:
    def __init__(self, data, left, right):
        self.data = data
        self.left = left
        self.right = right


class Pair:
    def __init__(self, node, state):
        self.node = node
        self.state = state


def construct(arr):
    root = Node(arr[0], None, None)
    rtp = Pair(root, 1);
    st = []
    st.append(rtp);

    idx = 0;
    while (len(st) > 0):
        top = st[-1];
        if top.state == 1:
            idx += 1
            top.state += 1
            if (arr[idx] != None):
                top.node.left = Node(arr[idx], None, None)
                lp = Pair(top.node.left, 1);
                st.append(lp);
            else:
                top.node.left = None;
        elif top.state == 2:
            idx += 1
            top.state += 1
            if (arr[idx] != None):
                top.node.right = Node(arr[idx], None, None);
                rp = Pair(top.node.right, 1);
                st.append(rp);
            else:
                top.node.right = None;
        else:
            st.pop();

    return root;


def display(node):
    if (node == None):
        return
    s = " <- " + str(node.data) + " -> ";
    left = "." if node.left is None else "" + str(node.left.data);
    right = "." if node.right is None else "" + str(node.right.data);
    s = left + s + right
    print(s)
    display(node.left)
    display(node.right)


def maxi(node):
    if node.right != None:
        return maxi(node.right)
    else:
        node.data


def removenode(node, data):
    if node == None:
        return None

    if data > node.data:
        node.right = removenode(node.right, data)
    elif data < node.data:
        node.left = removenode(node.left, data)
    else:
        if node.left != None and node.right != None:
            lmax = maxi(node.left)
            node.data = lmax
            node.left = removenode(node.left, lmax)
            return node
        elif node.left != None:
            return node.left
        elif node.right != None:
            return node.right
        else:
            return None
    return node


n = int(input())
values = list(map(str, input().split()))
arr = [0] * n
for i in range(0, n):
    if values[i] != "n":
        arr[i] = int(values[i])
    else:
        arr[i] = None
val = int(input())
root = construct(arr)
root = removenode(root, val)
display(root)
# 19
# 50 25 12 n n 37 30 n n n 75 62 n 70 n n 87 n n
# 50