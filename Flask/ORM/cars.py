from sqlalchemy import insert, update, delete, select
from connection_tables import cars_table, engine

class Cars:
    def __init__(self, Brand, Model, id_user = None):
        self.Brand = Brand
        self.Model = Model
        self.id_user = id_user

    def create_car(self, engine):
        stmt = cars_table.insert().values(Brand=self.Brand, Model = self.Model,id_user = self.id_user)
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

    def update_car(self, engine, id, new_Brand, new_Model):
        stmt = (update(cars_table).where(cars_table.c.id == id).values(Brand=new_Brand,Model = new_Model))
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def assign_car_to_user(self, engine, id, new_id_user):
        stmt = (update(cars_table).where(cars_table.c.id == id).values(id_user = new_id_user))
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def delete_car(self, engine, id):
        stmt = (delete(cars_table).where(cars_table.c.id == id))
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "Brand": output_record[1],
            "Model": output_record[2],
            "id_user": output_record[3],
        } 

    def select_all_cars(self, engine, id = None):

        if id is not None:
            stmt = (select(cars_table).where(cars_table.c.id == id))    
        else:
            stmt = (select(cars_table))

        with engine.connect() as conn:
            result = conn.execute(stmt)
            cars = result.fetchall()

            formatted_results = [self._format_output(car) for car in cars]
            return formatted_results




