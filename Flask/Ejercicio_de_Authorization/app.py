
from flask import Flask, request, jsonify, g
import cryptography
from generate_keys import private_key, public_key

from user_repo import User
from products_repo import Products
from invoice_repo import Invoices
from products_per_invoice_repo import ProductsPerInvoices

from jwt_manager import JWTManager
from connection import engine, validate_connection
from authorization import authorization_required

ACCESS_TOKEN_EXPIRATION = 60 * 15
REFRESH_TOKEN_EXPIRATION = 60 * 60 * 24 * 7

app = Flask("fruit-store")

jwt_manager = JWTManager(
    private_key=private_key,
    public_key=public_key,
    algorithm="RS256",
    access_expiration=ACCESS_TOKEN_EXPIRATION,
    refresh_expiration=REFRESH_TOKEN_EXPIRATION
)

user_repository = User(engine)
product_repository = Products(engine)
invoice_repository = Invoices(engine)
products_per_invoice_repository = ProductsPerInvoices(engine)


@app.route("/liveness", methods=["GET"])
def liveness():
    return jsonify(message="Service is running"), 200

@app.route("/register", methods=["POST"])
@authorization_required(jwt_manager, ["admin"])
def register():
    data = request.get_json()
    fullname = data.get("fullname")
    username = data.get("username")
    password = data.get("password")
    role = data.get("role")
    if not fullname or not username or not password:
        return jsonify(error="Missing required fields"), 400

    new_user = user_repository.insert_user(fullname,username,password,role)
    if not new_user:
        return jsonify(error="Could not create user"), 400

    return jsonify(message="User created successfully"), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify(error="Username and password are required"), 400

    user = user_repository.get_by_credentials(username, password)

    if user is None:
        return jsonify(error="Invalid username or password"), 401

    access_token, refresh_token = jwt_manager.generate_tokens(user.id,user.role)
    return jsonify(access_token=access_token,refresh_token=refresh_token), 200


@app.route("/me", methods=["GET"])
@authorization_required(jwt_manager ,["admin", "user"])
def me():
    user = user_repository.get_by_id(g.id)

    if user is None:
        return jsonify(error="User not found"), 404

    return jsonify(id=user.id,fullname=user.fullname,username=user.username,role=user.role), 200


@app.route("/refresh", methods=["POST"])
def refresh():
    data = request.get_json()
    refresh_token = data.get("refresh_token")

    if not refresh_token:
        return jsonify(error="Refresh token is required"), 400

    decoded = jwt_manager.decode_token(refresh_token, "refresh")
    if decoded is None:
        return jsonify(error="Invalid or expired refresh token"), 401

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    access_token, new_refresh_token = jwt_manager.generate_tokens(user.id,user.role)

    return jsonify(access_token=access_token,refresh_token=new_refresh_token), 200

#products

@app.route("/products", methods=["POST"])
@authorization_required(jwt_manager ,["admin"])
def post_product():
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400
        
    required_fields = ["name", "price", "entry_date", "stock"]
    for field in required_fields:
        if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
            return {"error": f"{field} is required"}, 400
    
    result = product_repository.insert_product(request_body["name"],request_body["price"],request_body["entry_date"],request_body["stock"])

    if not result:
        return {"error": "Could not create product"}, 500
    return {"data": request_body}, 201

@app.route("/products/<products_id>", methods=["PATCH"])
@authorization_required(jwt_manager, ["admin"])
def patch_product(products_id):
    products = product_repository.select_all_products()
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400

    for product in products:
        if str(product["id"]) == str(products_id):
            required_fields = ["name","price","entry_date","stock"]
            for field in required_fields:
                if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
                    return {"error": f"{field} is required"}, 400

            product_repository.update_product(products_id, request_body["name"],request_body["price"],request_body["entry_date"],request_body["stock"])
            return {"message": "product updated"}, 200
    return {"error": "product not found"}, 404

@app.route("/products/<product_id>", methods=["GET"])
@authorization_required(jwt_manager, ["admin", "user"])
def get_products(product_id):
    product = product_repository.select_all_products(product_id)

    if product is False:
        return jsonify(error="product not found"), 404

    return {"data": product}, 200

#invoice

@app.route("/invoices", methods=["POST"])
@authorization_required(jwt_manager, ["admin", "user"])
def post_invoice():
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400
        
    required_fields = ["id_user"]
    for field in required_fields:
        if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
            return {"error": f"{field} is required"}, 400
    
    result = invoice_repository.insert_invoice(request_body["id_user"])

    if not result:
        return {"error": "Unable to create invoice"}, 500
    return {"data": request_body}, 201

@app.route("/invoices/<invoices_id>", methods=["PATCH"])
@authorization_required(jwt_manager, ["admin"])
def patch_invoice(invoice_id):
    invoices = invoice_repository.select_all_invoices()
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400

    for invoice in invoices:
        if str(invoice["id"]) == str(invoice_id):
            required_fields = ["id_user"]
            for field in required_fields:
                if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
                    return {"error": f"{field} is required"}, 400

            product_repository.update_product(invoice_id, request_body["id_user"])
            return {"message": "invoice updated"}, 200
    return {"error": "invoice not found"}, 404

@app.route("/invoices/<invoices_id>", methods=["GET"])
@authorization_required(jwt_manager , ["admin", "user"])
def get_invoice(invoices_id):
    invoice = invoice_repository.select_all_invoices(invoices_id)

    if invoice is False:
        return jsonify(error="invoice not found"), 404

    return {"data": invoice}, 200

@app.route("/get_invoice_by_user_id", methods=["GET"])
@authorization_required(jwt_manager, ["admin", "user"])
def get_invoice_by_user_id():

    invoice = invoice_repository.get_invoice_by_userid(g.id)

    if invoice is False:
        return jsonify(error="No invoices found for this user"), 404

    return jsonify(invoice), 200

#products per invoice (PPI)

@app.route("/PPI", methods=["POST"])
@authorization_required(jwt_manager, ["admin", "user"])
def post_ppi():
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400
        
    required_fields = ["id_invoice","id_product","quantity"]
    for field in required_fields:
        if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
            return {"error": f"{field} is required"}, 400
    
    result = products_per_invoice_repository.insert_product_per_invoice(request_body["id_invoice"], request_body["id_product"], request_body["quantity"])

    if not result:
        return {"error": "Unable to process order"}, 500
    return {"data": request_body}, 201

@app.route("/PPI/<PPI_id>", methods=["PATCH"])
@authorization_required(jwt_manager, ["admin"])
def patch_ppi(PPI_id):
    invoices = products_per_invoice_repository.select_all_product_per_invoice()
    request_body = request.get_json()
    if not isinstance(request_body, dict):
        return {"error": "Invalid JSON body"}, 400

    for invoice in invoices:
        if str(invoice["id"]) == str(PPI_id):
            required_fields = ["id_product","new_quantity"]
            for field in required_fields:
                if field not in request_body or request_body[field] is None or str(request_body[field]).strip() == "":
                    return {"error": f"{field} is required"}, 400

            products_per_invoice_repository.update_product_per_invoice(PPI_id, request_body["id_product"],request_body["new_quantity"])
            return {"message": "invoice updated"}, 200
    return {"error": "invoice not found"}, 404

@app.route("/PPI/<PPI_id>", methods=["GET"])
@authorization_required(jwt_manager,["admin", "user"])
def get_ppi(PPI_id):
    invoice = products_per_invoice_repository.select_all_product_per_invoice(PPI_id)

    if invoice is False:
        return jsonify(error="invoice not found"), 404

    return {"data": invoice}, 200


if __name__ == "__main__":
    validate_connection()
    app.run(host="localhost", debug=True)