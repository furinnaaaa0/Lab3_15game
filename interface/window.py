import tkinter as tk
from tkinter import messagebox

from game.logic import GameLogic
from game.exceptions import GameError
from interface.game_board import GameBoard
from interface.menu import GameMenu


class GameWindow:
    """Главное окно игры в пятнашки."""

    BG = "#101827"
    PANEL = "#1C293B"
    TEXT = "#F1F5F9"
    MUTED = "#94A3B8"
    ACCENT = "#56A6F5"
    TILE = "#30445F"

    def __init__(self, root=None):
        if root is None:
            root = tk.Tk()
        self.root = root

        self.root.title("Fifteen Puzzle — Пятнашки")
        self.root.geometry("560x690")
        self.root.minsize(420, 560)
        self.root.configure(bg=self.BG)

        # Игровая логика
        self.game = GameLogic()

        # Параметры игры
        self.elapsed = 0
        self.timer_job = None
        self.game_finished = False
        self.timer_enabled = tk.BooleanVar(value=True)
        self.fullscreen = False

        self.create_interface()

        # Создание меню
        self.menu = GameMenu(
            self.root,
            self
        )

        # Обработка клавиатуры
        self.root.bind("<Up>", self.handle_key)
        self.root.bind("<Down>", self.handle_key)
        self.root.bind("<Left>", self.handle_key)
        self.root.bind("<Right>", self.handle_key)

        # Закрытие приложения
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.exit_game
        )

        # Обработка непредвиденных ошибок Tkinter
        self.root.report_callback_exception = self.handle_exception

        self.update_interface()
        self.start_timer()
