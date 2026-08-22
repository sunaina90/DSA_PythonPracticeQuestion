class Solution:
    def bracketvalid(self, s):
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in "([{":
                stack.append(char) #STACK IS LIFO STYLE - LAST IN FIRST OUT - THIS APPENDS (ADDS) TO THE STACK

            elif char in pairs:
                if not stack or stack.pop() != pairs[char]: #STACK.POP() REMOVES THE LAST ELEMENT FROM THE STACK AND RETURNS IT. IF THE STACK IS EMPTY OR THE LAST ELEMENT DOES NOT MATCH THE EXPECTED OPENING BRACKET, RETURN FALSE
                    
                    return False

        return not stack

    def main():
        solution = Solution()

        n = int(input("Enter number of test cases: "))

        for i in range(n):
            s = input(f"Enter test case {i + 1}: ")
            expected = input("Expected result (True/False): ")

            expected = expected.lower() == "true"

            result = solution.bracketvalid(s)

            status = "PASS" if result == expected else "FAIL"

            print(f"Input: {s!r} -> Output: {result} [{status}]")


if __name__ == "__main__":
    Solution.main()