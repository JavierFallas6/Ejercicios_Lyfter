from sqlalchemy import select, insert, update, delete
from connection import invoice_table

class Invoices:
    def __init__(self, engine):
        self.engine = engine

    def insert_invoice(self, id_user):
        stmt = invoice_table.insert().values(id_user = id_user)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()

    def update_invoice(self, id, id_user):
        stmt = (update(invoice_table).where(invoice_table.c.id == id).values(id_user = id_user))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.rowcount > 0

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
            stmt = (select(invoice_table).where(invoice_table.c.id == id))    
        else:
            stmt = (select(invoice_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            invoices = result.fetchall()

            formatted_results = [self._format_output(invoice) for invoice in invoices]
            return formatted_results    