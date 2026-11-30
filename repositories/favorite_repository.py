
from repositories.json_repository import JsonRepository


class FavoriteRepository:
    def __init__(self, file_path="db.json"):
        self.repository = JsonRepository(file_path)

    def get_all(self):
        data = self.repository.read()
        return data.get("favorites", [])

    def add(self, new_favorite):
        data = self.repository.read()
        favorites = data.get("favorites", [])

        favorites.append(new_favorite)
        data["favorites"] = favorites

        self.repository.write(data)
        return new_favorite

    def remove(self, user_id, product_id):
        data = self.repository.read()
        favorites = data.get("favorites", [])

        updated_favorites = [
            favorite for favorite in favorites
            if not (
                favorite["user_id"] == user_id
                and favorite["product_id"] == product_id
            )
        ]

        if len(updated_favorites) == len(favorites):
            return False

        data["favorites"] = updated_favorites
        self.repository.write(data)
        return True
