from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, DECIMAL, Date, ForeignKey

DB_URI = 'postgresql+psycopg2://postgres:PostgreSQL@localhost:5432/postgres'
engine = create_engine(DB_URI, echo= True)

metadata_obj = MetaData()

user_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("fullname" ,String, nullable= False),
    Column("username", String(30), unique=True, nullable=False),
    Column("password", String, nullable= False),
    Column("role", String, nullable= False, default="user")

)

products_table = Table(
    "products",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("name", String, nullable= False),
    Column("price", DECIMAL, nullable= False),
    Column("entry_date", Date, nullable= False),
    Column("stock", Integer, nullable= False)
)

invoice_table = Table(
    "invoices",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("id_user", ForeignKey("users.id"), nullable= False)
)

products_per_invoice_table = Table(
    "products_per_invoice",
    metadata_obj,
    Column("id", Integer, primary_key= True, nullable= False, autoincrement= True),
    Column("id_invoice", ForeignKey("invoices.id"), nullable= False),
    Column("id_product", ForeignKey("products.id"), nullable= False),
    Column("quantity", Integer, nullable= False),
    Column("price", DECIMAL, nullable= False)
)

def validate_connection():
    try:
        with engine.connect() as connection:
            print("Connection Successfull")
        metadata_obj.create_all(engine)
        print("Tables Validated")
        return True
    except Exception as error:
        print("Connection Failed:", error)
        return False
