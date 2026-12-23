from sqlalchemy import select, insert, update, delete
from connection import invoice_table

class Invoices:
    def __init__(self, engine):
        self.engine = engine

    def insert_invoice(self, id_user):
        try:
            stmt = invoice_table.insert().values(id_user = id_user)
            with self.engine.connect() as conn:
                result = conn.execute(stmt)
                conn.commit()
                return True
        except Exception as error:
            print("Error inserting a product into the database: ", error)
            return False      

    def delete_invoice(self, id):
        stmt = (delete(invoice_table).where(invoice_table.c.id == id))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "id_user": output_record[1],
        } 

    def select_all_invoices(self, id = None):
        if id is not None:
            stmt = (select(invoice_table).where(invoice_table.c.user_id == id))    
        else:
            stmt = (select(invoice_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            invoices = result.fetchall()

            if not invoices:
                return False

            formatted_results = [self._format_output(invoice) for invoice in invoices]
            return formatted_results    
