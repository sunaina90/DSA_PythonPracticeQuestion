#interative approach to print multiplication table of a given number
class Solution:
    def table(self, n):
        for i in range (1,11):
            print("%d * %d = %d" % (n, i, n*i))

if __name__ == "__main__":
    n = int(input("Enter a number: "))
    solution = Solution()
    solution.table(n)

#recursive approach to print multiplication table of a given number
"""
class Solution:
    def table(self, n, i=1):
        if i  == 11:
            return
        print (n, "*", i, "=", n*i))
        i +=1
        self.table(n, i)
if __name__ == "__main__": 

    n = int(input("Enter a number: ")
    solution = Solution()
    solution.table(n)
"""