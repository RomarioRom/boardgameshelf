# === Stage 12: Теги ===
# Project: BoardGameShelf
from collections import defaultdict


class GameTag:
    def __init__(self, name, game):
        self.name = name
        self.game = game

    def __repr__(self):
        return f"GameTag(name={self.name!r}, game={self.game.name!r})"


class TagCollection:
    def __init__(self):
        self._by_game = defaultdict(list)
        self._by_name = defaultdict(set)

    def add_tag(self, game, name):
        if not name:
            return False
        if name in self._by_name[game]:
            return False
        tag = GameTag(name, game)
        self._by_game[game].append(tag)
        self._by_name[game].add(name)
        return True

    def remove_tag(self, game, name):
        tags = self._by_game.get(game)
        if tags:
            for tag in tags:
                if tag.name == name:
                    tags.remove(tag)
                    self._by_name[game].discard(name)
                    return True
        return False

    def get_tags(self, game):
        return list(self._by_game.get(game, []))

    def find_by_name(self, name):
        return self._by_name.get(name, set())

    def find_games(self, name):
        games = set()
        for tags in self._by_name.get(name, set()):
            for tag in tags:
                games.add(tag.game)
        return games
