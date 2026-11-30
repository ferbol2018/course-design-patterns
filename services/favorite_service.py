
from repositories.favorite_repository import FavoriteRepository


class FavoriteService:
    def __init__(self, repository=None):
        self.repository = repository or FavoriteRepository()

    def get_all_favorites(self):
        return self.repository.get_all()

    def add_favorite(self, user_id, product_id):
        favorites = self.repository.get_all()

        # Evita registrar dos veces el mismo favorito.
        exists = any(
            favorite["user_id"] == user_id
            and favorite["product_id"] == product_id
            for favorite in favorites
        )

        if exists:
            return None

        new_favorite = {
            "user_id": user_id,
            "product_id": product_id
        }

        return self.repository.add(new_favorite)

    def remove_favorite(self, user_id, product_id):
        return self.repository.remove(user_id, product_id)
