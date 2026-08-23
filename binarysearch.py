def search_range(nums, target):
    def find_bound(is_first):
        lo, hi, res = 0, len(nums) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                res = mid
                if is_first:
                    hi = mid - 1
                else:
                    lo = mid + 1
            elif nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return res
    return [find_bound(True), find_bound(False)]


def main():
    nums = list(map(int, input("Enter the array elements separated by spaces: ").split())) #[5, 7, 7, 8, 8, 8, 10]
    tar = list(map(int, input("Enter the target numbers separated by spaces: ").split())) #[8, 6]
    nums.sort()
    for target in tar:
        print(f"target={target} -> {search_range(nums, target)}")


if __name__ == "__main__":
    main()