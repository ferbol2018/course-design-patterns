
from repositories.category_repository import CategoryRepository


class CategoryService:
    def __init__(self, repository=None):
        self.repository = repository or CategoryRepository()

    def get_all_categories(self):
        return self.repository.get_all()

    def get_category_by_id(self, category_id):
        return self.repository.get_by_id(category_id)

    def create_category(self, name):
        categories = self.repository.get_all()

        # Evita categorías duplicadas, sin distinguir mayúsculas.
        exists = any(
            category["name"].lower() == name.strip().lower()
            for category in categories
        )

        if exists:
            return None

        # Genera un identificador a partir del máximo existente.
        new_category = {
            "id": max(
                (category["id"] for category in categories),
                default=0
            ) + 1,
            "name": name.strip()
        }

        return self.repository.add(new_category)

    def delete_category(self, name):
        return self.repository.remove(name)
