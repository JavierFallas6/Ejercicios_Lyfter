from cryptography.hazmat.primitives import serialization

def load_private_key():
    with open("private_key.pem", "rb") as file:
        return serialization.load_pem_private_key(
            file.read(),
            password=None
        )

def load_public_key():
    with open("public_key.pem", "rb") as file:
        return serialization.load_pem_public_key(
            file.read()
        )