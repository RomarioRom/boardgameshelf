# === Stage 13: Группировка ===
# Project: BoardGameShelf
from collections import defaultdict


def group_games_by_genre(games):
    """Группирует игры по жанру и подсчитывает количество в каждой группе."""
    grouped = defaultdict(list)
    counts = defaultdict(int)

    for game in games:
        genre = game.get("genre") or game.get("жанр")
        grouped[genre].append(game)
        counts[genre] += 1

    return grouped, counts


def genre_summary(games):
    """Возвращает список кортежей (жанр, количество) отсортированный по убыванию."""
    grouped, counts = group_games_by_genre(games)
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)


def main():
    sample_games = [
        {"name": "Кодовые имена", "genre": "Кооператив", "players": 2, "duration": 45},
        {"name": "Катан", "genre": "Стратегия", "players": 4, "duration": 90},
        {"name": "Монополия", "genre": "Стратегия", "players": 6, "duration": 120},
        {"name": "Характеры", "genre": "Кооператив", "players": 3, "duration": 30},
        {"name": "Танграм", "genre": "Логика", "players": 1, "duration": 15},
    ]

    grouped, counts = group_games_by_genre(sample_games)

    print("Группы игр по жанру:")
    print("-" * 30)
    for genre, games_in_genre in grouped.items():
        print(f"Жанр: {genre}")
        print(f"  Количество: {len(games_in_genre)}")
        for game in games_in_genre:
            print(f"    - {game['name']}")
        print()

    print("Обзор по жанрам (жанр: количество):")
    for genre, count in genre_summary(sample_games):
        print(f"  {genre}: {count}")


if __name__ == "__main__":
    main()
