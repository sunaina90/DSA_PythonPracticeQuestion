class Solution:
    def isEven(self, n):
        rem = n % 2;
        if rem == 0:
            return True
        else:
            return False

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    solution = Solution()
    if solution.isEven(n):
        print(f"{n} is an even number.")
    else:
        print(f"{n} is an odd number.")
    


