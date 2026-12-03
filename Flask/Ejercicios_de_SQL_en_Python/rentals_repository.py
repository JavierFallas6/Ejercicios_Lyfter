
class RentalsRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def create_rental_record(self, id_car, id_user, status):
        try:

            car = self.db_manager.execute_query("SELECT id FROM lyfter_car_rental.cars " \
            "WHERE id = %s AND STATUS = 'Available'", (id_car))
            if not car:
                return False

            self.db_manager.execute_query("INSERT INTO lyfter_car_rental.rentals (id_car, id_user, " \
            "status) VALUES (%s,%s,%s)",
                *(id_car,id_user,status),)

            self.db_manager.execute_query("UPDATE lyfter_car_rental.cars " \
            "SET status = 'Rented' WHERE id = %s",
            (id_car)
            ) 

            print("Record added")
            return True

        except Exception as error: 
            print(f"Error inserting new rental: {error}")
            return False

    def _format_output(self, rental_record):
        return {
            "id": rental_record[0],
            "id_car": rental_record[1],
            "id_user": rental_record[2],
            "rental_date": rental_record[3],
            "status": rental_record[4],
        }            

    def update_rentals(self, _id, status):
        try:
            rental = self.db_manager.execute_query("SELECT id_car FROM lyfter_car_rental.rentals " \
            "WHERE id = %s AND status = 'Active';",(_id))

            if not rental:
                print("Already completed or returned")
                return False
            id_car = rental[0]
            
            self.db_manager.execute_query("UPDATE lyfter_car_rental.rentals SET status = %s  WHERE id = %s;" ,
                *(status,_id))

            if status in ["Returned", "Completed"]:
                self.db_manager.execute_query("UPDATE lyfter_car_rental.cars SET status = 'Available'  WHERE id = %s;" ,(id_car))

            print("Rental record updated successfully")
            return True

        except Exception as error: 
            print("Error updating record:" ,error)
            return False        

    def get_rentals_by_column(self, column_filter=None, _value=None):
        try:

            if column_filter is not None and _value is not None:
                results = self.db_manager.execute_query(f"SELECT id, id_car, id_user,rental_date, status FROM lyfter_car_rental.rentals WHERE {column_filter} = %s;" ,(_value,))
            else:
                results = self.db_manager.execute_query("SELECT id, id_car, id_user,rental_date, status FROM lyfter_car_rental.rentals;")

            formatted_results = [self._format_output(rental) for rental in results]
            return formatted_results

        except Exception as error: 
            print("Error getting Cars from the database:" ,error)
            return False