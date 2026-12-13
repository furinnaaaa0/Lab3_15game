class GameError(Exception):
    """Базовое исключение игры."""


class InvalidMoveError(GameError):
    """Недопустимое перемещение плитки."""


class InvalidBoardError(GameError):
    """Некорректное состояние игрового поля."""