import random
from .exceptions import InvalidMoveError, InvalidBoardError


class GameLogic:
    """Управление логикой игры в пятнашки."""

    SIZE = 4

    DIRECTIONS = {
        "Up": (1, 0),
        "Down": (-1, 0),
        "Left": (0, 1),
        "Right": (0, -1)
    }

    def __init__(self):
        self.board = []
        self.initial_board = []
        self.history = []
        self.moves = 0

        self.new_game()

    def create_solved_board(self):
        """Создание решённого игрового поля."""

        numbers = list(range(1, 16)) + [0]

        return [
            numbers[i:i + self.SIZE]
            for i in range(0, len(numbers), self.SIZE)
        ]

    def copy_board(self):
        """Создание копии игрового поля."""

        return [row[:] for row in self.board]

    def new_game(self):
        """Создание новой решаемой комбинации."""

        self.board = self.create_solved_board()
        previous_position = None

        for _ in range(300):
            empty_row, empty_col = self.find_empty()

            neighbors = self.get_neighbors(
                empty_row,
                empty_col
            )

            if previous_position in neighbors and len(neighbors) > 1:
                neighbors.remove(previous_position)

            new_row, new_col = random.choice(neighbors)

            previous_position = (empty_row, empty_col)

            self.swap_cells(
                empty_row,
                empty_col,
                new_row,
                new_col
            )

        self.initial_board = self.copy_board()
        self.history.clear()
        self.moves = 0

    def find_empty(self):
        """Поиск пустой ячейки."""

        for row in range(self.SIZE):
            for col in range(self.SIZE):
                if self.board[row][col] == 0:
                    return row, col

        raise InvalidBoardError(
            "На игровом поле отсутствует пустая ячейка."
        )

    def get_neighbors(self, row, col):
        """Получение координат соседних ячеек."""

        neighbors = []

        for dr, dc in self.DIRECTIONS.values():
            new_row = row + dr
            new_col = col + dc

            if (
                0 <= new_row < self.SIZE
                and 0 <= new_col < self.SIZE
            ):
                neighbors.append((new_row, new_col))

        return neighbors

    def swap_cells(self, row1, col1, row2, col2):
        """Обмен содержимого двух ячеек."""

        self.board[row1][col1], self.board[row2][col2] = (
            self.board[row2][col2],
            self.board[row1][col1]
        )

    def move(self, row, col):
        """Перемещение плитки мышью."""

        if not (
            0 <= row < self.SIZE
            and 0 <= col < self.SIZE
        ):
            raise InvalidMoveError(
                "Некорректные координаты плитки."
            )

        if self.board[row][col] == 0:
            return False

        empty_row, empty_col = self.find_empty()

        distance = (
            abs(row - empty_row)
            + abs(col - empty_col)
        )

        if distance != 1:
            return False

        self.history.append(self.copy_board())

        self.swap_cells(
            row,
            col,
            empty_row,
            empty_col
        )

        self.moves += 1

        return True

    def move_direction(self, direction):
        """Перемещение плитки клавиатурой."""

        if direction not in self.DIRECTIONS:
            raise InvalidMoveError(
                "Неизвестное направление перемещения."
            )

        empty_row, empty_col = self.find_empty()

        dr, dc = self.DIRECTIONS[direction]

        row = empty_row + dr
        col = empty_col + dc

        if not (
            0 <= row < self.SIZE
            and 0 <= col < self.SIZE
        ):
            return False

        return self.move(row, col)

    def undo_move(self):
        """Отмена последнего хода."""

        if not self.history:
            return False

        self.board = self.history.pop()
        self.moves -= 1

        return True

    def restart_game(self):
        """Возвращение к первоначальной комбинации."""

        if not self.initial_board:
            return

        self.board = [
            row[:] for row in self.initial_board
        ]

        self.history.clear()
        self.moves = 0

    def is_solved(self):
        """Проверка завершения игры."""

        expected = list(range(1, 16)) + [0]

        current = [
            value
            for row in self.board
            for value in row
        ]

        return current == expected
