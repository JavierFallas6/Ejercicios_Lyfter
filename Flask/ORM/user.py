from sqlalchemy import insert, update, delete, select
from connection_tables import user_table

class User:
    def __init__(self,engine):
        self.engine = engine

    def create_user(self, fullname):
        stmt = user_table.insert().values(fullname=fullname)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

    def update_user(self, id, new_fullname):
        stmt = (update(user_table).where(user_table.c.id == id).values(fullname=new_fullname))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def delete_user(self, id):
        stmt = (delete(user_table).where(user_table.c.id == id))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "fullname": output_record[1],
        } 

    def select_all_users(self, id = None):

        if id is not None:
            stmt = (select(user_table).where(user_table.c.id == id))    
        else:
            stmt = (select(user_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            users = result.fetchall()

            formatted_results = [self._format_output(user) for user in users]
            return formatted_results

