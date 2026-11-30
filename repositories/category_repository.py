
from repositories.json_repository import JsonRepository


class CategoryRepository:
    def __init__(self, file_path="db.json"):
        self.repository = JsonRepository(file_path)

    def get_all(self):
        data = self.repository.read()
        return data.get("categories", [])

    def get_by_id(self, category_id):
        categories = self.get_all()
        return next(
            (category for category in categories
             if category["id"] == category_id),
            None
        )

    def add(self, new_category):
        data = self.repository.read()
        categories = data.get("categories", [])

        categories.append(new_category)
        data["categories"] = categories

        self.repository.write(data)
        return new_category

    def remove(self, category_name):
        data = self.repository.read()
        categories = data.get("categories", [])

        updated_categories = [
            category for category in categories
            if category["name"].lower() != category_name.lower()
        ]

        if len(updated_categories) == len(categories):
            return False

        data["categories"] = updated_categories
        self.repository.write(data)
        return True
