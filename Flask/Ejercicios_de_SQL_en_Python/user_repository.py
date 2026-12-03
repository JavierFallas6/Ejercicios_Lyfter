
class UserRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def create_users(self, name, email, username, password, birth_of_date, status):
        try:
            self.db_manager.execute_query("INSERT INTO lyfter_car_rental.users (name, email, " \
            "username, password, birth_of_date, status) VALUES (%s,%s,%s,%s,%s,%s)",
                *(name, email, username, password, birth_of_date, status),)

            print("User(s) added")
            return True

        except Exception as error: 
            print("Error inserting new user")
            return False

    def _format_user(self, user_record):
        return {
            "id": user_record[0],
            "name": user_record[1],
            "email": user_record[2],
            "username": user_record[3],
            "password": user_record[4],
            "birth_of_date": user_record[5],
            "status": user_record[6],
        }            

    def update_user(self, _id, status):
        try:
            self.db_manager.execute_query("UPDATE lyfter_car_rental.users SET status = %s  WHERE id = %s;" ,
                *(status,_id))

            print("User updated successfully")
            return True

        except Exception as error: 
            print("Error updating user:" ,error)
            return False        

    def get_users_by_column(self, column_filter=None, _value=None):
        try:
            if column_filter is not None and _value is not None:
                results = self.db_manager.execute_query(f"SELECT id, name, email, username, password, birth_of_date,status FROM lyfter_car_rental.users WHERE {column_filter} = %s;" ,(_value,))

            else:
                results = self.db_manager.execute_query("SELECT id, name, email, username, " \
                "password, birth_of_date, status FROM lyfter_car_rental.users;")

            formatted_results = [self._format_user(user) for user in results]
            return formatted_results

        except Exception as error: 
            print("Error getting a user from the database:" ,error)
            return False