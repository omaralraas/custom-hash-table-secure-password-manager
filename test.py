from hash_table import HashTable
from hash_table_open import HashTableOpen
from security import generate_salt, hash_password, verify_password


def test_insert_and_search():
    table = HashTable()
    salt = generate_salt()
    hashed = hash_password("password123", salt)

    table.insert("example.com", "user1", hashed, salt)
    result = table.search("example.com")

    assert result is not None
    assert result.username == "user1"
    print("✔ test_insert_and_search passed")


def test_update_existing_key():
    table = HashTable()
    salt = generate_salt()

    table.insert("example.com", "user1", "hash1", salt)
    table.insert("example.com", "user2", "hash2", salt)

    result = table.search("example.com")

    assert result.username == "user2"
    print("✔ test_update_existing_key passed")


def test_collision_handling():
    table = HashTable(capacity=2)
    table.load_factor_threshold = 10  # prevent resizing
    salt = generate_salt()

    # Insert multiple items that must share only 2 buckets
    table.insert("a", "user", "hash", salt)
    table.insert("b", "user", "hash", salt)
    table.insert("c", "user", "hash", salt)
    table.insert("d", "user", "hash", salt)

    # Now we are guaranteed collisions because only 2 buckets exist
    chain_found = False

    for bucket in table.table:
        count = 0
        current = bucket
        while current:
            count += 1
            current = current.next
        if count > 1:
            chain_found = True

    assert chain_found
    print("✔ test_collision_handling passed")


def test_delete_head_node():
    table = HashTable(capacity=2)
    salt = generate_salt()

    table.insert("site1", "user", "hash", salt)
    table.insert("site2", "user", "hash", salt)

    assert table.delete("site1") is True
    print("✔ test_delete_head_node passed")


def test_delete_middle_node():
    table = HashTable(capacity=2)
    salt = generate_salt()

    table.insert("a", "user", "hash", salt)
    table.insert("b", "user", "hash", salt)
    table.insert("c", "user", "hash", salt)

    assert table.delete("b") is True
    print("✔ test_delete_middle_node passed")


def test_resize_trigger():
    table = HashTable(capacity=2)
    salt = generate_salt()

    for i in range(10):
        table.insert(f"site{i}", "user", "hash", salt)

    assert table.resize_count > 0
    print("✔ test_resize_trigger passed")


def test_load_factor():
    table = HashTable(capacity=4)
    salt = generate_salt()

    for i in range(3):
        table.insert(f"site{i}", "user", "hash", salt)

    load_factor = table.size / table.capacity
    assert load_factor <= 0.7
    print("✔ test_load_factor passed")


def test_open_addressing():
    table = HashTableOpen(capacity=4)

    for i in range(10):
        table.insert(f"key{i}", "value")

    assert table.search("key5") == "value"
    print("✔ test_open_addressing passed")


def test_security_hashing():
    salt = generate_salt()
    password = "securePassword!"

    hashed = hash_password(password, salt)

    assert verify_password(hashed, password, salt)
    assert not verify_password(hashed, "wrongPassword", salt)

    print("✔ test_security_hashing passed")


def stress_test():
    table = HashTable()
    salt = generate_salt()

    for i in range(10000):
        table.insert(f"site{i}", "user", "hash", salt)

    assert table.size == 10000
    print("✔ stress_test (10000 inserts) passed")


if __name__ == "__main__":
    test_insert_and_search()
    test_update_existing_key()
    test_collision_handling()
    test_delete_head_node()
    test_delete_middle_node()
    test_resize_trigger()
    test_load_factor()
    test_open_addressing()
    test_security_hashing()
    stress_test()

    print("\nALL TESTS PASSED SUCCESSFULLY ")
