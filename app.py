from flask import Flask, jsonify, request
from data import products

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    """
    Homepage route that returns a welcome message in JSON format.
    """
    return jsonify({"message": "Welcome to the Products API!"}), 200

@app.route("/products", methods=["GET"])
def get_products():
    """
    GET /products
    - Without query params: return all products.
    - With ?category=<name>: return only products in that category (case-insensitive).
    """
    # Get the 'category' query parameter, e.g. /products?category=books
    category = request.args.get("category")

    if category:
        # Normalize category to lower case for consistent comparison
        category = category.lower()

        # Filter products whose 'category' matches the requested one
        filtered_products = [
            p for p in products
            if p.get("category", "").lower() == category
        ]

        # Always return a list (even if it is empty)
        return jsonify(filtered_products), 200

    # If no category is provided, return all products
    return jsonify(products), 200


@app.route("/products/<int:id>", methods=["GET"])
def get_product_by_id(id):
    """
    GET /products/<id>
    - Return a single product by its ID.
    - If no product is found, return a JSON error with 404 status code.
    """
    # Loop through the products to find a match by "id"
    for product in products:
        if product.get("id") == id:
            # When found, return this product as JSON
            return jsonify(product), 200

    # If we exit the loop, the product was not found
    return jsonify({"error": "Product not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
