class Node:
    def __init__(self,data=None , next=None):
        self.data=data
        self.next=next
class linkedList:
    def __init__(self):
        self.head=None
    def insert_at_begining(self,data):
        node = Node(data,self.head)
        self.head=node
    def Print_ll(self):
        if self.head is None:
            print("linked list is empty")
            return
        itr=self.head
        llstr=""
        while itr:
            llstr += str(itr.data) + "-->"
            itr = itr.next
        print(llstr)
if __name__ == '__main__':
    ll = linkedList()
    ll.insert_at_begining(10)
    ll.insert_at_begining(5)
    ll.insert_at_begining(8)
    ll.Print_ll()
