from connection_tables import validate_connection, engine
from addresses import Address
from user import User
from cars import Cars


def main():
    validate_connection()

    user = User(engine)
    cars = Cars(engine)
    address = Address(engine)


    user.create_user("Javier Fallas")
    user.create_user("Carlos Rodriguez")
    print("All users:", user.select_all_users())
    result = user.update_user(1, "Javier Updated")
    print("User updated:", result)


    cars.create_car("Toyota", "Corolla")
    cars.create_car("Honda", "Civic")
    print("All cars:", cars.select_all_cars())
    print("Car with ID 1:", cars.select_all_cars(1))
    result = cars.update_car(1, "Toyota", "Yaris")
    print("Car updated:", result)
    result = cars.assign_car_to_user(1, 1)
    print("Car assigned:", result)



    address.create_address("San Jose, Costa Rica", 1)
    address.create_address("Heredia, Costa Rica", 1)
    print("All addresses:", address.select_all_addresses())
    result = address.update_address(1,"Alajuela, Costa Rica")
    print("Address updated:", result)


if __name__ == "__main__":
    main()







