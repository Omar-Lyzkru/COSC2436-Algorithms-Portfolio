
from typing import Any

class HashTable:
    def __init__(self, size: int):
        """Initialize the hash table with given size.
        Args:
            size: The size of the hash table.
        """
        self.size = size
        self.table = [None] * size

    def hash_function(self, key: Any) -> int:
        """Compute the hash value for a given key.
        Args:
            key: The key to hash.
        Returns:
            Hash value as an integer.
        """
        return hash(key) % self.size

    def insert(self, key: Any, value: Any) -> None:
        """Insert a key-value pair into the hash table.
        Args:
            key: The key to insert.
            value: The value associated with the key.
        """
        index = self.hash_function(key)

        # Linear probing: search for an empty slot or matching key
        for i in range(self.size):
            probe_index = (index + i) % self.size

            # Empty slot found — insert here
            if self.table[probe_index] is None:
                self.table[probe_index] = (key, value)
                return

            # Key already exists — update the value
            if self.table[probe_index][0] == key:
                self.table[probe_index] = (key, value)
                return

        raise Exception("Hash table is full")

    def search(self, key: Any) -> Any:
        """Search for the value associated with a key in the hash table.
        Args:
            key: The key to search for.
        Returns:
            The value associated with the key, or None if not found.
        """
        index = self.hash_function(key)

        # Linear probing: search from the hash index
        for i in range(self.size):
            probe_index = (index + i) % self.size

            # Empty slot — key doesn't exist
            if self.table[probe_index] is None:
                return None

            # Key found — return its value
            if self.table[probe_index][0] == key:
                return self.table[probe_index][1]

        return None  # Key not found after full scan


if __name__ == "__main__":
    hash_table = HashTable(10)
    hash_table.insert("apple", 100)
    hash_table.insert("banana", 200)
    hash_table.insert("orange", 300)
    print(hash_table.search("apple"))   # 100
    print(hash_table.search("banana"))  # 200
    print(hash_table.search("orange"))  # 300
    print(hash_table.search("grape"))   # None