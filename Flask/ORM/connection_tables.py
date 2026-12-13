from sqlalchemy import create_engine, MetaData , Table, Column, Integer, String, ForeignKey

DB_URI = 'postgresql+psycopg2://postgres:PostgreSQL@localhost:5432/postgres'
engine = create_engine(DB_URI, echo=True)

metadata_obj = MetaData()

user_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("fullname" ,String, nullable= False)
)

address_table = Table(
    "address",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("full_address", String, nullable= False),
    Column("id_user", ForeignKey("users.id"), nullable= False)
)

cars_table = Table(
    "cars",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("brand", String, nullable= False),
    Column("model", String, nullable= False),
    Column("id_user", ForeignKey("users.id"), nullable= True)
)

def validate_connection():
    try:
        with engine.connect() as connection:
            print("Connection successful!")

        metadata_obj.create_all(engine)
        print("Tables validated successfully!")

        return True

    except Exception as error:
        print("Connection failed:", error)
        return False