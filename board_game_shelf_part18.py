# === Stage 18: Массовое обновление ===
# Project: BoardGameShelf
boardgameshelf.batch_update.py

from dataclasses import dataclass, field
from typing import Callable, List, Optional, TypeVar, Generic


@dataclass
class Game:
    title: str
    genre: str
    min_players: int
    max_players: int
    duration: int


T = TypeVar("T")


@dataclass
class ChangePreview:
    target_type: str
    matched: int
    changes: list


def _match_by_predicate(predicate: Callable[[Game], bool], games: List[Game]) -> List[Game]:
    return [game for game in games if predicate(game)]


def _match_by_property(property_name: str, expected_value, games: List[Game]) -> List[Game]:
    return [game for game in games if getattr(game, property_name) == expected_value]


def preview_batch_update(
    games: List[Game],
    condition: Callable[[Game], bool],
    mutation: Callable[[Game], None],
) -> ChangePreview:
    matched = _match_by_predicate(condition, games)
    preview_changes = []
    for game in matched:
        snapshot = dict(game)
        mutation(game)
        preview_changes.append((snapshot, game))
    return ChangePreview(
        target_type="Game",
        matched=len(matched),
        changes=preview_changes,
    )


def preview_update_all_matching(
    games: List[Game],
    property_name: str,
    expected_value,
    new_value,
) -> ChangePreview:
    matched = _match_by_property(property_name, expected_value, games)
    preview_changes = []
    for game in matched:
        snapshot = dict(game)
        setattr(game, property_name, new_value)
        preview_changes.append((snapshot, game))
    return ChangePreview(
        target_type="Game",
        matched=len(matched),
        changes=preview_changes,
    )


def preview_increase_duration(
    games: List[Game],
    min_duration: int,
    by_seconds: int,
) -> ChangePreview:
    matched = [game for game in games if game.duration >= min_duration]
    preview_changes = []
    for game in matched:
        snapshot = dict(game)
        game.duration += by_seconds
        preview_changes.append((snapshot, game))
    return ChangePreview(
        target_type="Game",
        matched=len(matched),
        changes=preview_changes,
    )


def preview_set_genre(
    games: List[Game],
    genre: str,
    exclude_genres: Optional[List[str]] = None,
) -> ChangePreview:
    exclude_set = set(exclude_genres) if exclude_genres else set()
    matched = [game for game in games if game.genre not in exclude_set]
    preview_changes = []
    for game in matched:
        snapshot = dict(game)
        game.genre = genre
        preview_changes.append((snapshot, game))
    return ChangePreview(
        target_type="Game",
        matched=len(matched),
        changes=preview_changes,
    )


def preview_tag_outdated(
    games: List[Game],
    max_year: int,
    tag: str = "outdated",
) -> ChangePreview:
    matched = [game for game in games if getattr(game, "year", 9999) <= max_year]
    preview_changes = []
    for game in matched:
        snapshot = dict(game)
        setattr(game, "tags", getattr(game, "tags", []) + [tag])
        preview_changes.append((snapshot, game))
    return ChangePreview(
        target_type="Game",
        matched=len(matched),
        changes=preview_changes,
    )
