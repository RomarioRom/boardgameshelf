# === Stage 16: Поиск дубликатов ===
# Project: BoardGameShelf
def normalize_title(title):
    return " ".join(title.lower().split())


def normalize_genre(genre):
    return " ".join(genre.lower().split())


def normalize_players(players):
    return int(players)


def normalize_duration(duration):
    return int(duration)


def normalize_game(game):
    return (
        normalize_title(getattr(game, "title", "")),
        normalize_genre(getattr(game, "genre", "")),
        normalize_players(getattr(game, "players", "")),
        normalize_duration(getattr(game, "duration", "")),
    )


def find_duplicate_games(games):
    groups = {}
    for game in games:
        key = normalize_game(game)
        groups.setdefault(key, []).append(game)
    duplicates = [group for group in groups.values() if len(group) > 1]
    return duplicates


if __name__ == "__main__":
    games = [
        {"title": "Catan", "genre": "Strategy", "players": 3, "duration": 60},
        {"title": "  catan ", "genre": "strategy", "players": 3, "duration": 60},
        {"title": "Ticket to Ride", "genre": "Family", "players": 4, "duration": 120},
        {"title": "Ticket to Ride", "genre": "Family", "players": 4, "duration": 120},
    ]
    for group in find_duplicate_games(games):
        for game in group:
            print(game)
