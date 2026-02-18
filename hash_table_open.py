class HashTableOpen:
    """
    Hash table using open addressing (linear probing).
    """

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.load_factor_threshold = 0.7
        self.table = [None] * self.capacity

        self.collision_count = 0
        self.resize_count = 0

    def _hash(self, key):
        hash_value = 0
        prime = 31

        for char in key:
            hash_value = (hash_value * prime + ord(char)) % self.capacity

        return hash_value

    def insert(self, key, value):
        index = self._hash(key)

        while self.table[index] is not None:
            self.collision_count += 1
            if self.table[index][0] == key:
                self.table[index] = (key, value)
                return
            index = (index + 1) % self.capacity

        self.table[index] = (key, value)
        self.size += 1

        if self.size / self.capacity > self.load_factor_threshold:
            self._resize()

    def search(self, key):
        index = self._hash(key)
        start_index = index

        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]

            index = (index + 1) % self.capacity
            if index == start_index:
                break

        return None

    def _resize(self):
        self.resize_count += 1
        old_table = self.table
        self.capacity *= 2
        self.table = [None] * self.capacity
        self.size = 0

        for item in old_table:
            if item is not None:
                self.insert(item[0], item[1])
