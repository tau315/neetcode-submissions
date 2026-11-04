class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val
    def insert(self, node):
        before = self.right.prev

        before.next = node
        node.prev = before
        node.next = self.right
        self.right.prev = node

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            new_node = Node(key, value)
            self.insert(new_node)
            self.cache[key] = new_node
        else:
            new_node = Node(key, value)
            self.insert(new_node)
            self.cache[key] = new_node
            if len(self.cache) > self.capacity:
                lru_node = self.left.next
                del self.cache[lru_node.key]
                self.remove(lru_node)
            
