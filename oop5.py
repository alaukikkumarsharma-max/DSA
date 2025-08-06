class person:
    def __init__(self,age,name):
        self.age=age
        self.name=name
    def __str__(self):
        return f"age is:{self.age},name is:{self.name}"
class emp(person):
    def __init__(self,age,name,id,sal):
        super().__init__(age,name)
        self.id=id
        self.sal=sal
    def income(self):
        return self.sal
    def __str__(self):
        st=super().__str__()
        return f"{st},id is:{self.id},sal is:{self.sal}"
class maneger(emp):
    def __init__(self,age,name,id,sal,bonus):
        super().__init__(age,name,id,sal)
        self.bonus=bonus
    def income(self):
        return self.sal+self.bonus
    def __str__(self):
        s=super().__str__()
        return f"{s},bonus is:{self.bonus}"
a=maneger(25,"nidhi",4,25000,3000)
print(a)
print(a.income())
print(emp.income(a))