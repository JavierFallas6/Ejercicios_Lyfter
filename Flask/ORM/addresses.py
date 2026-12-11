from sqlalchemy import insert, update, delete, select
from connection_tables import address_table

class Address:
    def __init__(self,engine):
        self.engine = engine

    def create_address(self,full_address, id_user):
        stmt = address_table.insert().values(full_address=full_address, id_user = id_user)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

    def update_address(self, id, new_full_address):
        stmt = (update(address_table).where(address_table.c.id == id).values(full_address=new_full_address))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def delete_address(self, id):
        stmt = (delete(address_table).where(address_table.c.id == id))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "full_address": output_record[1],
            "id_user": output_record[2],
        } 

    def select_all_addresses(self, id = None):

        if id is not None:
            stmt = (select(address_table).where(address_table.c.id == id))    
        else:
            stmt = (select(address_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            addresses = result.fetchall()

            formatted_results = [self._format_output(address) for address in addresses]
            return formatted_results




