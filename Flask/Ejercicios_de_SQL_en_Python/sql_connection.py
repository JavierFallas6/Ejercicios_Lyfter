import psycopg2

class PgManager:
    def __init__(self,db_manager, user, password,host, port=5432):
        self.db_manager = db_manager
        self.user = user
        self.password = password
        self.host = host
        self.port = port

        self.connection = self.create_connection()
        if self.connection:
            self.cursor = self.connection.cursor() 
            print("Connected to database")
        

    def create_connection(self):
        try:
            connection = psycopg2.connect(
                dbname = self.db_manager,
                user = self.user,
                password = self.password,
                host = self.host,
                port = self.port
            )
            return connection
        except Exception as error:
            print("Error connecting to the database:", error)
            return None

    def close_connection(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("Connection Closed")

    def execute_query(self, query, *args):
        self.cursor.execute(query, args)
        self.connection.commit()

        if self.cursor.description:
            results = self.cursor.fetchall()
            return results


    