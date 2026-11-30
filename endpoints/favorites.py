from flask_restful import Resource, reqparse
from services.favorite_service import FavoriteService
from security.auth_decorator import require_token


class FavoritesResource(Resource):
    def __init__(self):
        self.service = FavoriteService()

    @require_token
    def get(self):
        return self.service.get_all_favorites(), 200

    @require_token
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            'user_id',
            type=int,
            required=True,
            help='User ID'
        )
        parser.add_argument(
            'product_id',
            type=int,
            required=True,
            help='Product ID'
        )

        args = parser.parse_args()

        new_favorite = self.service.add_favorite(
            args['user_id'],
            args['product_id']
        )

        if new_favorite is None:
            return {'message': 'Favorite already exists'}, 400

        return {
            'message': 'Product added to favorites',
            'favorite': new_favorite
        }, 201

    @require_token
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            'user_id',
            type=int,
            required=True,
            help='User ID'
        )
        parser.add_argument(
            'product_id',
            type=int,
            required=True,
            help='Product ID'
        )

        args = parser.parse_args()

        deleted = self.service.remove_favorite(
            args['user_id'],
            args['product_id']
        )

        if not deleted:
            return {'message': 'Favorite not found'}, 404

        return {'message': 'Product removed from favorites'}, 200
