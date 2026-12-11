from sqlalchemy import insert, update, delete, select
from connection_tables import cars_table

class Cars:
    def __init__(self,engine ):
        self.engine = engine

    def create_car(self,brand, model, id_user = None):
        stmt = cars_table.insert().values(brand=brand, model = model,id_user = id_user)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

    def update_car(self, id, new_brand, new_model):
        stmt = (update(cars_table).where(cars_table.c.id == id).values(brand=new_brand,model = new_model))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def assign_car_to_user(self, id, new_id_user):
        stmt = (update(cars_table).where(cars_table.c.id == id).values(id_user = new_id_user))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def delete_car(self, id):
        stmt = (delete(cars_table).where(cars_table.c.id == id))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "brand": output_record[1],
            "model": output_record[2],
            "id_user": output_record[3],
        } 

    def select_all_cars(self, id = None):

        if id is not None:
            stmt = (select(cars_table).where(cars_table.c.id == id))    
        else:
            stmt = (select(cars_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            cars = result.fetchall()

            formatted_results = [self._format_output(car) for car in cars]
            return formatted_results




