import os

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

# Obtener la carpeta donde está este script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Generar clave privada
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Guardar clave privada
private_path = os.path.join(BASE_DIR, "private.pem")

with open(private_path, "wb") as file:
    file.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
    )

# Generar clave pública
public_key = private_key.public_key()

public_path = os.path.join(BASE_DIR, "public.pem")

with open(public_path, "wb") as file:
    file.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("Claves generadas correctamente.")
print("Private key:", private_path)
print("Public key:", public_path)