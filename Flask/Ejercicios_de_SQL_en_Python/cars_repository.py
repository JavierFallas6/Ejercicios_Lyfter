
class CarsRepository:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def create_car(self, brand, model, year,status):
        try:
            self.db_manager.execute_query("INSERT INTO lyfter_car_rental.cars (brand, model, " \
            "year,status) VALUES (%s,%s,%s,%s)",
                *(brand, model, year,status),)

            print("Car(s) added")
            return True

        except Exception as error: 
            print("Error inserting new car")
            return False


    def _format_output(self, car_record):
        return {
            "id": car_record[0],
            "brand": car_record[1],
            "model": car_record[2],
            "year": car_record[3],
            "status": car_record[4],
        }            


    def get_all_cars(self):
        try:
            results = self.db_manager.execute_query("SELECT id, brand, model, year, " \
            "status FROM lyfter_car_rental.cars;")

            formatted_results = [self._format_output(car) for car in results]
            return formatted_results

        except Exception as error: 
            print("Error getting cars from the database:" ,error)
            return False

    def update_car(self, _id,status):
        try:
            self.db_manager.execute_query("UPDATE lyfter_car_rental.cars SET status = %s  WHERE id = %s;" ,
                *(status,_id))

            print("Car updated successfully")
            return True

        except Exception as error: 
            print("Error updating car:" ,error)
            return False        
