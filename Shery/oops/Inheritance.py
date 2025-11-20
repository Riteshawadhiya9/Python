class Factory:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def show(self):
        return f"heyy!!"

class Factory1:
    def __init__(self):
        print("Hello")
        

class Honda(Factory1,Factory):
    def __init__(self, a, b, c,d):
        super().__init__(a, b, c)
        self.d = d

# obj1 = Factory(1,"Ritesh",26)        
# print(obj1.a)
# print(obj1.b)

obj1 = Honda(1,2,"Ritesh","Kratika")
print(obj1.c)
print(obj1.d)