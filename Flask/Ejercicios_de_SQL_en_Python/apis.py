from sql_connection import PgManager
from user_repository import UserRepository
from cars_repository import CarsRepository
from rentals_repository import RentalsRepository
from flask import Flask, request

app = Flask(__name__)


db_manager = PgManager(
    db_manager="postgres",
    user="postgres",
    password="PostgreSQL",
    host="localhost"
)

users_repo = UserRepository(db_manager)
car_repo = CarsRepository(db_manager)
rental_repo = RentalsRepository(db_manager)


# -----------------primera parte, cuando voy a hacer el merge los quito pero es para guiarme por donde voy.
@app.route("/users", methods=["POST"])
def post_user():
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400
        
    required_fields = ["name", "email", "username", "password", "birth_of_date","status"]
    for field in required_fields:
        if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
            return {"error": f"{field} is required"}, 400

        
    valid_status = ["Active", "Inactive", "In debt"]
    if request_body["status"] not in valid_status:
        return {"error": "Invalid Status"}, 400
    
    users_repo.create_users(request_body["name"],request_body["email"],request_body["username"],request_body["password"],request_body["birth_of_date"],request_body["status"])

    return {"data": request_body}, 201

@app.route("/cars", methods=["POST"])
def post_car():
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400
        
    required_fields = ["brand", "model", "year", "status"]
    for field in required_fields:
        if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
            return {"error": f"{field} is required"}, 400

        
    valid_status = ["Available", "Rented"]
    if request_body["status"] not in valid_status:
        return {"error": "Invalid Status"}, 400
    
    car_repo.create_car(request_body["brand"],request_body["model"],request_body["year"],request_body["status"])

    return {"data": request_body}, 201

@app.route("/rentals", methods=["POST"])
def post_rental():
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400
        
    required_fields = ["id_car", "id_user", "status"]
    for field in required_fields:
        if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
            return {"error": f"{field} is required"}, 400

        
    valid_status = ["Active", "Returned", "Completed"]
    if request_body["status"] not in valid_status:
        return {"error": "Invalid Status"}, 400
    
    rental_repo.create_rental_record(request_body["id_car"],request_body["id_user"],request_body["status"])

    return {"data": request_body}, 201


#---------------------------parte 2
@app.route("/cars/<car_id>", methods=["PATCH"])
def patch_car(car_id):
    cars = car_repo.get_all_cars()
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400

    for car in cars:
        if str(car["id"]) == str(car_id):
            required_fields = ["status"]
            for field in required_fields:
                if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
                    return {"error": f"{field} is required"}, 400

            valid_status = ["Available", "Rented"]
            if request_body["status"] not in valid_status:
                return {"error": "Invalid Status"}, 400
            
            car_repo.update_car(car_id, request_body["status"])
            return {"message": "Car status updated"}, 200
    return {"error": "Car not found"}, 404

@app.route("/users/<user_id>", methods=["PATCH"])
def patch_user(user_id):
    users = users_repo.get_all_users()
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400

    for user in users:
        if str(user["id"]) == str(user_id):
            required_fields = ["status"]
            for field in required_fields:
                if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
                    return {"error": f"{field} is required"}, 400

            valid_status = ["Active", "Inactive","In debt"]
            if request_body["status"] not in valid_status:
                return {"error": "Invalid Status"}, 400
            
            users_repo.update_user(user_id, request_body["status"])
            return {"message": "User status updated"}, 200
    return {"error": "User not found"}, 404

@app.route("/rentals/<rental_id>", methods=["PATCH"])
def patch_rentals(rental_id):
    users = users_repo.get_all_users()
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400

    for user in users:
        if str(user["id"]) == str(rental_id):
            required_fields = ["status"]
            for field in required_fields:
                if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
                    return {"error": f"{field} is required"}, 400

            valid_status = ["Active", "Returned","Completed"]
            if request_body["status"] not in valid_status:
                return {"error": "Invalid Status"}, 400
            
            rental_repo.update_rentals(rental_id, request_body["status"])
            return {"message": "rental status updated"}, 200
    return {"error": "User not found"}, 404

#--------------- parte 3
@app.route("/users", methods=["GET"])
def get_users():
    users = users_repo.get_all_users()
    filters = request.args

    filtered_users = users

    for column, value in filters.items():
        filtered_users = list(filter(lambda user: str(user[column]).lower() == value.lower(),filtered_users)
        )

    return {"data": filtered_users}, 200


@app.route("/cars", methods=["GET"])
def get_cars():
    cars = car_repo.get_all_cars()
    filters = request.args

    filtered_cars = cars

    for column, value in filters.items():
        filtered_cars = list(filter(lambda car: str(car[column]).lower() == value.lower(),filtered_cars)
        )

    return {"data": filtered_cars}, 200

@app.route("/rentals", methods=["GET"])
def get_rentals():
    rentals = rental_repo.get_all_rentals()
    filters = request.args

    filtered_rentals = rentals

    for column, value in filters.items():
        filtered_rentals = list(filter(lambda rental: str(rental[column]).lower() == value.lower(),filtered_rentals))

    return {"data": filtered_rentals}, 200

if __name__ == "__main__":
    app.run(host="localhost", debug=True)