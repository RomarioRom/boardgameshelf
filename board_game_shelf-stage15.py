# === Stage 15: Быстрые фильтры ===
# Project: BoardGameShelf
import datetime


def _today():
    return datetime.date.today()


def _iso_today():
    return _today().isoformat()


def _iso_this_week():
    today = _today()
    monday = today - datetime.timedelta(days=today.weekday())
    sunday = monday + datetime.timedelta(days=6)
    return monday.isoformat(), sunday.isoformat()


def _iso_overdue():
    today = _today()
    return today.isoformat(), today.isoformat()


def filter_games_by_date(games, kind):
    games = list(games)

    if kind == "today":
        return [g for g in games if g.date == _iso_today()]

    if kind == "this_week":
        start, end = _iso_this_week()
        return [g for g in games if start <= g.date <= end]

    if kind == "overdue":
        start, end = _iso_overdue()
        return [g for g in games if g.date <= start]

    raise ValueError("Неизвестный фильтр: %r" % kind)


def filter_games(games, kind):
    if kind not in ("today", "this_week", "overdue"):
        raise ValueError("Неизвестный фильтр: %r" % kind)
    return filter_games_by_date(games, kind)
