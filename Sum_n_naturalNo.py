class Solution:
    def findSum(self, n):
        sum = 0
        i = 1
        while i <=n:
            sum += i
            i += 1
        return sum

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    solution = Solution()
    result = solution.findSum(n)
    print(f"The sum of first {n} natural numbers is: {result}")

    #recursive approach to find the sum of first n natural numbers - if n ==1: return 1 return n + findSum(n-1)
    #mathematical approach to find the sum of first n natural numbers - return n * (n+1)//2
    