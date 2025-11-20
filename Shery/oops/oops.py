# class Factory:
#     def __init__(self,a,b,c):
#         print(a,b,c)


# Factory(1,2,3)        

class Factory:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c
    def show(self):
        # print(f"heyy!!\n {self.a} {self.b} {self.c}")    
        return f"heyy!!\n {self.a} {self.b} {self.c}"

obj = Factory(1,2,3)

print(obj.a)
# obj.show()
print(obj.show())
# Factory.show()
        