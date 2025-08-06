class Node:
    def __init__(self,data):
        self.data=data
        self.ref=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def print_ll(self):  #traversal algo
        if self.head is None:
            print("linked list is empty")
        else:
            n=self.head
            while n is not None:
                print(n.data)
                n=n.ref
    def add_begin(self,data):
        new_node=Node(data)
        new_node.ref=self.head
        self.head=new_node
obj=Node(20)
obj=Node(90)
obj2=Linkedlist()    
obj.add_begin(10)
obj.add_begin(15)
obj.print_ll()



