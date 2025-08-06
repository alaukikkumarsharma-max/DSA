class Treenode:
    def __init__(self,data):
        self.data=data
        self.children=[]
        self.parant=None
    def addchild(self,child):
        child.parant=self
        self.children.append(child)
    def print_tree(self):
        print(self.data)
        for child in self.children:
            child.print_tree()
def bould_function(self):
    root = Treenode("electronic")

    loptop = Treenode("loptop")
    loptop.addchild(Treenode("mis"))
    loptop.addchild(Treenode("asus"))
    loptop.addchild(Treenode("mac"))
    tv=Treenode("tv")
    tv.addchild(Treenode("lg"))
    tv.addchild(Treenode("nokia"))
    radio=Treenode("radio")
    radio.addchild(Treenode("am"))
    radio.addchild(Treenode("fm"))

    root.addchild(loptop)
    root.addchild(tv)
    root.addchild(radio)

    root.print_tree()

if __name__=='__main__':
    bould_function('self')
    pass