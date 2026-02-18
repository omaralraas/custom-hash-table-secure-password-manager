class Node:
    """
    Node for linked list used in separate chaining.
    Stores credential data.
    """

    def __init__(self, website, username, password_hash, salt):
        self.website = website
        self.username = username
        self.password_hash = password_hash
        self.salt = salt
        self.next = None
