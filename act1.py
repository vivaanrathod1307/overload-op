class n:
    def __init__(self,value):
        self.value=value
    def __equal__(self,other):
        if(self.value==other.value):
            return"they are not equal"
        else:
            return"they are equal"
n1=n(3)
n2=n(4)
print(n1.value,n2.value)
print(n1==n2)