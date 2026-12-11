from connection_tables import address_table, engine
from addresses import Address
from user import User


if __name__ == "__main__":
    user1 = User("Javier Fallas")
    user1.create_user(engine)
    
    users = user1.select_all_users(engine)
    print(users)

