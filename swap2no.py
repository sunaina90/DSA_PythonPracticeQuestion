"""#with 3rd variable 
class Solution:
    def swap(self, a, b):
        temp = a
        a = b
        b = temp
        return a, b

if __name__ == "__main__":  
    
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    solution = Solution()
    a, b = solution.swap(a, b)
    print(f"After swapping: a = {a}, b = {b}") """

#without 3rd variable
class Solution:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    a = a + b
    b = a - b   
    a = a - b
    print(f"After swapping: a = {a}, b = {b}")

#can use XOR in place of + and - 
#can use 
"""def swap(self, a, b):
    return b, a
a = 10
b = 20
a, b = swap(a, b)
print(f"After swapping: a = {a}, b = {b}")"""
