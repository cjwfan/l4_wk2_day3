# Skincare API

This Flask API stores and returns skincare products.

## Routes

 `GET /` - Returns a welcome message.
 `GET /products` - Returns all products.
 `GET /products/<product_id>` - Returns one product by its ID.
 `POST /products` - Creates a new product.

## Run the Server

Install the required packages:
py -m pip install -r requirements.txt

Start the server:
flask run

## Test a Route
In Postman, send a GET request to: http://127.0.0.1:5000/products