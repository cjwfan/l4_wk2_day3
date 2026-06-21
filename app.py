from flask import Flask, request
from products import products

app = Flask(__name__)



@app.route("/")
def home():
    return "This is my skincare API!"

@app.route("/products")
def get_products():
    return products

@app.route("/products/<int:product_id>")
def get_product_by_id(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    
    return {"error": "Product not found"}, 404

@app.route("/products", methods=["POST"])
def create_product():
    body = request.get_json() or {}

    if "name" not in body or "category" not in body or "skin_type" not in body:
        return {"error": "Missing a required field"}, 400
    
    new_product = {
        "id": len(products) + 1,
        "name": body["name"],
        "category": body["category"],
        "skin_type": body["skin_type"]
    }
    
    products.append(new_product)

    return new_product, 201