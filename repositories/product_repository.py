
from repositories.json_repository import JsonRepository


class ProductRepository:
    def __init__(self, file_path="db.json"):
        self.repository = JsonRepository(file_path)

    def get_all(self):
        data = self.repository.read()
        return data.get("products", [])

    def get_by_id(self, product_id):
        products = self.get_all()
        return next(
            (product for product in products if product["id"] == product_id),
            None
        )

    def get_by_category(self, category):
        products = self.get_all()
        return [
            product for product in products
            if product["category"].lower() == category.lower()
        ]

    def add(self, new_product):
        data = self.repository.read()
        products = data.get("products", [])

        products.append(new_product)
        data["products"] = products

        self.repository.write(data)
        return new_product
