import time
from hash_table import HashTable
from hash_table_open import HashTableOpen


def benchmark(n=10000):
    print(f"\nRunning benchmark with {n} inserts\n")

    chaining = HashTable()
    open_address = HashTableOpen()

    start = time.perf_counter()
    for i in range(n):
        chaining.insert(f"site{i}", "user", "hash", b"salt")
    chaining_time = time.perf_counter() - start

    start = time.perf_counter()
    for i in range(n):
        open_address.insert(f"site{i}", "value")
    open_time = time.perf_counter() - start

    print("=== Separate Chaining ===")
    print(f"Time: {chaining_time:.4f}s")
    print(f"Collisions: {chaining.collision_count}")
    print(f"Resizes: {chaining.resize_count}")
    print(f"Final Load Factor: {chaining.size / chaining.capacity:.4f}")
    print(f"Average Chain Length: {chaining.average_chain_length():.2f}")

    print("\n=== Open Addressing (Linear Probing) ===")
    print(f"Time: {open_time:.4f}s")
    print(f"Collisions: {open_address.collision_count}")
    print(f"Resizes: {open_address.resize_count}")
    print(f"Final Load Factor: {open_address.size / open_address.capacity:.4f}")


if __name__ == "__main__":
    benchmark(10000)
