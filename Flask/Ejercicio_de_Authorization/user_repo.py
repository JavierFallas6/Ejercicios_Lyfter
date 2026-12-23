from sqlalchemy import insert, update, select, delete
from connection import user_table

class User:
    def __init__(self, engine):
        self.engine = engine

    def insert_user(self, fullname,username,password, role):
        try:
            stmt = user_table.insert().values(fullname = fullname, username = username, password = password, role = role).returning(user_table.c.id)
            with self.engine.connect() as conn:
                result = conn.execute(stmt)
                conn.commit()
            return True
        except Exception as error:
            print("Error inserting a user into the database: ", error)
            return False        

    def get_by_credentials(self, username, password):
        stmt = select(user_table).where(
            user_table.c.username == username,
            user_table.c.password == password,
        )
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()

    def get_by_id(self, user_id):
        stmt = select(user_table).where(user_table.c.id == user_id)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()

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
            "username": output_record[2],
            "role": output_record[4]
        } 
    
    def select_all_users(self, id = None):
        if id is not None:
            stmt = (select(user_table).where(user_table.c.id == id))    
        else:
            stmt = (select(user_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            users = result.fetchall()

            if not users:
                return False
            
            formatted_results = [self._format_output(user) for user in users]
            return formatted_results