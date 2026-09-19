from collections import Counter
def isAnagram(s,t):
    return Counter (s) == Counter(t)

def main():
    tests = [("listen", "silent", True), ("api", "pai", True), ("test", "best", False)]
    """s = input("Enter the first string: ")
    t = input("Enter the second string: ")
    expected = input("Expected result (True/False): ")"""
    for s, t, expected in tests:
        result = isAnagram(s, t)
        status = "PASS" if result == expected  else "FAIL" #for input from user add """.lower() == "true")""" post expected.
        print(f"Input: s={s!r}, t={t!r} -> Output: {result} [{status}]")

if __name__ == "__main__":
    main()