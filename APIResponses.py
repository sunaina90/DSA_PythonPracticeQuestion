#deduplicating API response IDs

def dedupe(items):
        seen = set()
        result =[]
        for item in items:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result

def find_dup(items):
        seen = set()
        duplicates = set()
        for item in items:
            if item in seen:
                duplicates.add(item)
            seen.add(item)
        return sorted(duplicates)

def main():
        api_ids = list(map(int, input("Enter API IDs separated by spaces: ").split())) #[101, 102, 101, 104, 102, 105, 103]
        print(f"Original API IDs:, {api_ids}")
        print(f"Deduplicated API IDs:", dedupe(api_ids))
        print(f"Duplicate API IDs:", find_dup(api_ids))

if __name__ == "__main__":
    main()
