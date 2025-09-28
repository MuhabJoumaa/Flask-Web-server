import json

from flask import Flask, request, jsonify


class Product:
    def __init__(self, name, description, keywords, user_ratings, cost, quantity):
        self._name = name
        self._description = description
        self._keywords = keywords
        self._ratings = user_ratings
        self._cost = cost
        self._quantity = quantity

    def get_name(self):
        return self._name

    def get_description(self):
        return self._description

    def get_keywords(self):
        return self._keywords

    def get_ratings(self):
        return self._ratings

    def get_cost(self):
        return self._cost

    def get_quantity(self):
        return self._quantity

    def to_json(self):
        return json.dumps(self.__dict__)


app = Flask(__name__)

products = [
    Product("iPhone 15", "The latest iPhone from Apple", ["smartphone", "apple"], 4.5, 999, 10),
    Product("Samsung Galaxy S24", "The latest flagship from Samsung", ["smartphone", "samsung"], 4.2, 899, 15),
    Product("Google Pixel 8", "The latest Pixel phone from Google", ["smartphone", "google"], 4.1, 699, 20),
    Product("MacBook Air 15", "The latest MacBook Air from Apple", ["laptop", "apple"], 4.7, 999, 5),
    Product("Dell XPS 16", "The latest XPS 13 from Dell", ["laptop", "dell"], 4.6, 899, 10),
    Product("HP Spectre x360", "The latest Spectre x360 from HP", ["laptop", "hp"], 4.5, 1099, 12),
]


@app.route("/products", methods=["GET"])
def get_products():
    name = request.args.get("name")
    keywords = request.args.get("keyword").split(',')
    min_cost = request.args.get("min_cost")
    max_cost = request.args.get("max_cost")
    filtered_products = []
    for product in products:
        for keyword in keywords:
            if name and product.get_name() != name:
                continue
            if keyword and keyword not in product.get_keywords():
                continue
            if min_cost and product.get_cost() < float(min_cost):
                continue
            if max_cost and product.get_cost() > float(max_cost):
                continue
            filtered_products.append(product.to_json())
    return jsonify(filtered_products)


if __name__ == "__main__":
    app.run()
