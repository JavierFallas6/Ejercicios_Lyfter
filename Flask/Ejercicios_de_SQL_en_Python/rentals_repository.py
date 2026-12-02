
class RentalsRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def create_rental_record(self, id_car, id_user, status):
        try:
            self.db_manager.execute_query("INSERT INTO lyfter_car_rental.rentals (id_car, id_user, " \
            "status) VALUES (%s,%s,%s)",
                *(id_car,id_user,status),)

            print("Record added")
            return True

        except Exception as error: 
            print("Error inserting new rental")
            return False

    def _format_output(self, rental_record):
        return {
            "id": rental_record[0],
            "id_car": rental_record[1],
            "id_user": rental_record[2],
            "rental_date": rental_record[3],
            "status": rental_record[4],
        }            

    def get_all_rentals(self):
        try:
            results = self.db_manager.execute_query("SELECT id, id_car, id_user,rental_date, " \
            "status FROM lyfter_car_rental.rentals;")

            formatted_results = [self._format_output(rental) for rental in results]
            return formatted_results

        except Exception as error: 
            print("Error getting record from the database:" ,error)
            return False

    def update_rentals(self, _id, status):
        try:
            self.db_manager.execute_query("UPDATE lyfter_car_rental.rentals SET status = %s  WHERE id = %s;" ,
                *(status,_id))

            print("Rental record updated successfully")
            return True

        except Exception as error: 
            print("Error updating record:" ,error)
            return False        
