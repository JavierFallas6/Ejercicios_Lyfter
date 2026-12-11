from sqlalchemy import create_engine, MetaData , Table, Column, Integer, String, ForeignKey

DB_URI = 'postgresql+psycopg2://postgres:PostgreSQL@localhost:5432/postgres'
engine = create_engine(DB_URI, echo=True)

try:
    connection = engine.connect()
    print("Connection successful!")
    connection.close()
except Exception as e:
    print("Connection failed:", e)

metadata_obj = MetaData()

user_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("Fullname" ,String, nullable= False)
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
    Column("Brand", String, nullable= False),
    Column("Model", String, nullable= False),
    Column("id_user", ForeignKey("users.id"), nullable= True)
)

metadata_obj.create_all(engine)