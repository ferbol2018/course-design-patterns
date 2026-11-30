from repositories.product_repository import ProductRepository


class ProductService:
    def __init__(self, repository=None):
        self.repository = repository or ProductRepository()

    def get_all_products(self):
        return self.repository.get_all()

    def get_product_by_id(self, product_id):
        return self.repository.get_by_id(product_id)

    def get_products_by_category(self, category):
        return self.repository.get_by_category(category)

    def create_product(self, name, category, price):
        products = self.repository.get_all()

        new_product = {
            'id': max((p['id'] for p in products), default=0) + 1,
            'name': name,
            'category': category,
            'price': price
        }

        self.repository.add(new_product)

        return new_product