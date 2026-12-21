from sqlalchemy import select, insert, update, delete
from connection import products_per_invoice_table, products_table

class ProductsPerInvoices:
    def __init__(self, engine):
        self.engine = engine

    def insert_product_per_invoice(self, id_invoice, id_product, quantity):
        try:
            with self.engine.begin() as conn:
                stmt = select(products_table.c.stock,products_table.c.price ).where(products_table.c.id == id_product)
                result = conn.execute(stmt)
                product = result.fetchone()
                stock = product[0]
                product_price = product[1]
                available_stock = stock - quantity

                if available_stock < 0:
                    return False
                stmt = (update(products_table).where(products_table.c.id == id_product).values(stock=available_stock))
                conn.execute(stmt)

                stmt = products_per_invoice_table.insert().values(id_invoice = id_invoice, id_product = id_product, quantity = quantity, price = product_price)
                conn.execute(stmt)
            return True

        except Exception as error:
            print("could not create products per invoice:", error)
            return False

## lo quise hacer para tanto nuevo producto pero me enrede y lo simplifique a solo actualizarle la cantidad 
    def update_product_per_invoice(self, id, id_product, new_quantity ):
        try:
            with self.engine.begin() as conn:

                stmt = select(products_per_invoice_table.c.quantity).where(products_per_invoice_table.c.id == id)

                result = conn.execute(stmt)
                currnet_product = result.fetchone()
                old_quantity = currnet_product[0]


                stmt = select(products_table.c.stock).where(products_table.c.id == id_product)
                result = conn.execute(stmt)
                product = result.fetchone()
                stock = product[0]

                return_to_original_stock = stock + old_quantity
                updated_stock = return_to_original_stock - new_quantity

                if updated_stock < 0:
                    return False

                stmt = (update(products_table).where(products_table.c.id == id_product).values(stock = updated_stock))
                conn.execute(stmt)

                stmt = (update(products_per_invoice_table).where(products_per_invoice_table.c.id == id).values(quantity = new_quantity))
                conn.execute(stmt)

            return True
        except Exception as error:
            print("Error updating invoice:", error)
            return False

    def delete_product_per_invoice(self, id):
        stmt = (delete(products_per_invoice_table).where(products_per_invoice_table.c.id == id))
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.rowcount > 0

    def _format_output(self, output_record):
        return {
            "id": output_record[0],
            "id_invoice": output_record[1],
            "id_product": output_record[2],
            "quantity": output_record[3],
            "price": output_record[4]
        } 

    def select_all_product_per_invoice(self, id = None):
        if id is not None:
            stmt = (select(products_per_invoice_table).where(products_per_invoice_table.c.id == id))    
        else:
            stmt = (select(products_per_invoice_table))

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            products_per_invoices = result.fetchall()

            if not products_per_invoices:
                return False
            
            formatted_results = [self._format_output(product_invoice) for product_invoice in products_per_invoices]
            return formatted_results    