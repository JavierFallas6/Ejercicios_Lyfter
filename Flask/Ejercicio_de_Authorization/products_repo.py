from sqlalchemy import select, insert, update, delete
from connection import products_table

class Products:
    def __init__(self, engine):
        self.engine = engine

    def insert_product(self, name, price, entry_date,stock):
        try:    
            stmt = products_table.insert().values(name = name, price = price, entry_date = entry_date, stock =stock)
            with self.engine.connect() as conn:
                result = conn.execute(stmt)
                conn.commit()
                return True
        except Exception as error:
            print("Error inserting a product into the database: ", error)
            return False        

    def update_product(self, id, name, price, entry_date,stock):
        stmt = (update(products_table).where(products_table.c.id == id).values(name = name, price = price, entry_date = entry_date, stock =stock))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.rowcount > 0

    def delete_product(self, id):
        stmt = (delete(products_table).where(products_table.c.id == id))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "name": output_record[1],
            "price": output_record[2],
            "entry_date": output_record[3],
            "stock": output_record[4],
        } 

    def select_all_products(self, id = None):
        if id is not None:
            stmt = (select(products_table).where(products_table.c.id == id))    
        else:
            stmt = (select(products_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            products = result.fetchall()

            if not products:
                return False

            formatted_results = [self._format_output(product) for product in products]
            return formatted_results    