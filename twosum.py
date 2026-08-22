class Solution:
    def twosum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num]= i
        return []

    def main():
        nums = list(map(int, input("Enter a list of numbers separated by spaces: ").split()))
        target = int(input("Enter the target number: "))
        solution = Solution()
        result = solution.twosum(nums, target)
        if result == []:
            print("[]")
            print(f"No two numbers add up to {target}.")    
        else:
            print(f"Indices of the two numbers that add up to {target} are: {result}")

if __name__ == "__main__":
    Solution.main() 