from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache)> self.capacity:
            self.cache.popitem(last=False)

def main():
    cache = LRUCache(2)
    cache.put("/users/1","response_A")
    cache.put("/users/2","response_B")
    print(cache.get("/users/1"))
    cache.put("/users/3","response_C")
    print(cache.get("/users/2"))
    print(cache.get("/users/3"))

if __name__ == "__main__":
    main()


"""if user input required
  capacity = int(input("Enter cache capacity: "))
    cache = LRUCache(capacity)

    n = int(input("Enter number of operations: "))

    for _ in range(n):
        operation = input("Enter operation (PUT key value / GET key): ").split()

        if operation[0].upper() == "PUT":
            key = operation[1]
            value = operation[2]
            cache.put(key, value)
            print("Cache:", dict(cache.cache))

        elif operation[0].upper() == "GET":
            key = operation[1]
            print("Output:", cache.get(key))
            print("Cache:", dict(cache.cache))

"""