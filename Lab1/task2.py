# Implementation of class to perform basic arithimatic operation

class calc:
    
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self):
        return self.a+self.b
    
    def sub(self):
        return self.a-self.b

    def mul(self):
        return self.a*self.b

    def div(self):
        if self.b != 0:
            return self.a/self.b
        else :
            return "Error cant be division by zero"

calculator = calc(10,4)
print("Addition : ",calculator.add())

