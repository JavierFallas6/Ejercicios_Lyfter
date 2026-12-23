from user_repo import User
from connection import engine, validate_connection

def create_admin():

    validate_connection()

    user_repository = User(engine)

    result = user_repository.insert_user(
        fullname="Administrator",
        username="admin",
        password="admin123",
        role="admin"
    )

    if result:
        print("Admin created successfully")
    else:
        print("Could not create admin")


if __name__ == "__main__":
    create_admin()