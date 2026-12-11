from sqlalchemy import insert, update, delete, select
from connection_tables import user_table, engine

class User:
    def __init__(self, fullname):
        self.fullname = fullname

    def create_user(self, engine):
        stmt = user_table.insert().values(Fullname=self.fullname)
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

    def update_user(self, engine, id, new_fullname):
        stmt = (update(user_table).where(user_table.c.id == id).values(Fullname=new_fullname))
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def delete_user(self, engine, id):
        stmt = (delete(user_table).where(user_table.c.id == id))
        with engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "Fullname": output_record[1],
        } 

    def select_all_users(self, engine, id = None):

        if id is not None:
            stmt = (select(user_table).where(user_table.c.id == id))    
        else:
            stmt = (select(user_table))

        with engine.connect() as conn:
            result = conn.execute(stmt)
            users = result.fetchall()

            formatted_results = [self._format_output(user) for user in users]
            return formatted_results

