from flask_restful import Resource, reqparse
from flask import request
from repositories.product_repository import ProductRepository
from security.auth_decorator import require_token

class ProductsResource(Resource):
    def __init__(self):
        # Se utiliza el repositorio para acceder a los productos.
        self.repository = ProductRepository()

    @require_token
    def get(self, product_id=None):
        # Obtiene el posible filtro de categoría.
        category_filter = request.args.get('category')

        # Consulta los productos que pertenecen a una categoría.
        if category_filter:
            return self.repository.get_by_category(category_filter)

        # Busca un producto específico por su identificador.
        if product_id is not None:
            product = self.repository.get_by_id(product_id)

            if product is not None:
                return product

            return {'message': 'Product not found'}, 404

        # Si no hay filtros, devuelve todos los productos.
        return self.repository.get_all()

    @require_token
    def post(self):
        # Define los campos obligatorios para crear un producto.
        parser = reqparse.RequestParser()
        parser.add_argument(
            'name', type=str, required=True,
            help='Name of the product'
        )
        parser.add_argument(
            'category', type=str, required=True,
            help='Category of the product'
        )
        parser.add_argument(
            'price', type=float, required=True,
            help='Price of the product'
        )

        args = parser.parse_args()

        # Consulta los productos para calcular el siguiente ID.
        products = self.repository.get_all()

        new_product = {
            # Utiliza el mayor ID existente para evitar duplicados.
            'id': max((p['id'] for p in products), default=0) + 1,
            'name': args['name'],
            'category': args['category'],
            'price': args['price']
        }

        # Delega la persistencia del nuevo producto al repositorio.
        self.repository.add(new_product)

        return {'mensaje': 'Product added', 'product': new_product}, 201
