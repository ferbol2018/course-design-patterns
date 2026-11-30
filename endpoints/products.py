from flask_restful import Resource, reqparse
from flask import request
from services.product_service import ProductService
from security.auth_decorator import require_token

class ProductsResource(Resource):
    def __init__(self):
        # Se utiliza el servicio para gestionar las operaciones de productos.
        self.service = ProductService()

    @require_token
    def get(self, product_id=None):
        # Obtiene el posible filtro de categoría.
        category_filter = request.args.get('category')

        # Consulta los productos que pertenecen a una categoría.
        if category_filter:
            return self.service.get_products_by_category(category_filter)

        # Busca un producto específico por su identificador.
        if product_id is not None:
            product = self.service.get_product_by_id(product_id)

            if product is not None:
                return product

            return {'message': 'Product not found'}, 404

        # Si no hay filtros, devuelve todos los productos.
        return self.service.get_all_products()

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

        # Delega la creación del producto al servicio.
        new_product = self.service.create_product(
            args['name'],
            args['category'],
            args['price']
        )

        return {'mensaje': 'Product added', 'product': new_product}, 201