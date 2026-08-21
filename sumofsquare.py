class Solution:
    def sumsquare(self, n):
        return sum([i**2 for i in range (1, n + 1)])

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    solution = Solution()
    result = solution.sumsquare(n)
    print(f"The sum of squares of first {n} natural numbers is: {result}")

    #or return n * (n+1) * (2 * n + 1)//6
    