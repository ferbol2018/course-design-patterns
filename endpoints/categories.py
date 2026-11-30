
from flask_restful import Resource, reqparse
from services.category_service import CategoryService
from security.auth_decorator import require_token


class CategoriesResource(Resource):
    def __init__(self):
        self.service = CategoryService()

    @require_token
    def get(self, category_id=None):
        if category_id is not None:
            category = self.service.get_category_by_id(category_id)

            if category is not None:
                return category

            return {'message': 'Category not found'}, 404

        return self.service.get_all_categories()

    @require_token
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            'name',
            type=str,
            required=True,
            help='Name of the category'
        )

        args = parser.parse_args()
        category_name = args['name'].strip()

        if not category_name:
            return {'message': 'Category name is required'}, 400

        new_category = self.service.create_category(category_name)

        if new_category is None:
            return {'message': 'Category already exists'}, 400

        return {
            'message': 'Category added successfully',
            'category': new_category
        }, 201

    @require_token
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            'name',
            type=str,
            required=True,
            help='Name of the category'
        )

        args = parser.parse_args()
        category_name = args['name'].strip()

        if not category_name:
            return {'message': 'Category name is required'}, 400

        deleted = self.service.delete_category(category_name)

        if not deleted:
            return {'message': 'Category not found'}, 404

        return {'message': 'Category removed successfully'}, 200
