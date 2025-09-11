class Calc:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
           return "Cannot divide by zero."
        return a / b
    
object1 = Calc()
print(object1.add(10, 5))        # Output: 15
print(object1.subtract(10, 5))   # Output: 5
print(object1.multiply(10, 5))   # Output: 50       
print(object1.divide(10, 5))     # Output: 2.0
print(object1.divide(10, 0))     # Output: Cannot divide by zero.




