# === Stage 19: Избранное ===
# Project: BoardGameShelf
import uuid


class Favorite:
    game_id: str
    is_favorite: bool = True

    def __init__(self, game_id: str) -> None:
        self.game_id = game_id
        self.is_favorite = True

    def __repr__(self) -> str:
        return f"Favorite(game_id={self.game_id}, is_favorite={self.is_favorite})"


class FavoriteCollection:
    def __init__(self) -> None:
        self._favorites = {}

    def add_favorite(self, game_id: str) -> Favorite:
        self._favorites[game_id] = Favorite(game_id)
        return self._favorites[game_id]

    def remove_favorite(self, game_id: str) -> None:
        self._favorites.pop(game_id, None)

    def is_favorite(self, game_id: str) -> bool:
        return game_id in self._favorites

    def toggle_favorite(self, game_id: str) -> bool:
        if game_id in self._favorites:
            self.remove_favorite(game_id)
            return False
        self.add_favorite(game_id)
        return True

    def get_favorite(self, game_id: str) -> Favorite | None:
        return self._favorites.get(game_id)

    def list_favorites(self) -> list[Favorite]:
        return list(self._favorites.values())

    def clear(self) -> None:
        self._favorites.clear()
