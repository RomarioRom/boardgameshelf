# === Stage 17: Слияние записей ===
# Project: BoardGameShelf
from typing import Any


def merge_game_records(
    record_a: dict[str, Any],
    record_b: dict[str, Any],
    winner: str,
) -> dict[str, Any]:
    """Объединяет две записи игры, выбирая победителя для каждого поля."""
    merged: dict[str, Any] = {}
    for field in record_a:
        value_a = record_a[field]
        value_b = record_b.get(field)
        merged[field] = _choose(value_a, value_b, winner)
    for field in record_b:
        if field not in merged:
            merged[field] = record_b[field]
    merged["_winner"] = winner
    return merged


def _choose(value_a: Any, value_b: Any, winner: str) -> Any:
    if value_a == value_b:
        return value_a
    if winner == "a":
        return value_a
    if winner == "b":
        return value_b
    raise ValueError(f"Неизвестный победитель: {winner!r}")
