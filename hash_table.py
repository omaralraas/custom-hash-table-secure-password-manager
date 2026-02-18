from node import Node


class HashTable:
    """
    Custom hash table using separate chaining.
    """

    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.load_factor_threshold = 0.7
        self.table = [None] * self.capacity

        # Benchmarking metrics
        self.collision_count = 0
        self.resize_count = 0

    def _hash(self, key):
        hash_value = 0
        prime = 31

        for char in key:
            hash_value = (hash_value * prime + ord(char)) % self.capacity

        return hash_value

    def insert(self, website, username, password_hash, salt):
        index = self._hash(website)
        new_node = Node(website, username, password_hash, salt)

        if self.table[index] is None:
            self.table[index] = new_node
        else:
            self.collision_count += 1
            current = self.table[index]

            while current:
                if current.website == website:
                    current.username = username
                    current.password_hash = password_hash
                    current.salt = salt
                    return
                if current.next is None:
                    break
                current = current.next

            current.next = new_node

        self.size += 1

        if self.size / self.capacity > self.load_factor_threshold:
            self._resize()

    def search(self, website):
        index = self._hash(website)
        current = self.table[index]

        while current:
            if current.website == website:
                return current
            current = current.next

        return None

    def delete(self, website):
        index = self._hash(website)
        current = self.table[index]
        previous = None

        while current:
            if current.website == website:
                if previous:
                    previous.next = current.next
                else:
                    self.table[index] = current.next

                self.size -= 1
                return True

            previous = current
            current = current.next

        return False

    def _resize(self):
        self.resize_count += 1
        old_table = self.table
        self.capacity *= 2
        self.table = [None] * self.capacity
        self.size = 0

        for head in old_table:
            current = head
            while current:
                self.insert(
                    current.website,
                    current.username,
                    current.password_hash,
                    current.salt
                )
                current = current.next

    def average_chain_length(self):
        total_length = 0
        non_empty_buckets = 0

        for bucket in self.table:
            if bucket:
                non_empty_buckets += 1
                current = bucket
                length = 0
                while current:
                    length += 1
                    current = current.next
                total_length += length

        if non_empty_buckets == 0:
            return 0

        return total_length / non_empty_buckets
