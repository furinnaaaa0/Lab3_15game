import tkinter as tk
from tkinter import messagebox


class GameMenu:
    """Главное меню приложения."""

    def __init__(self, root, game_window):
        self.root = root
        # Элементы интерфейса
        self.content = None
        self.moves_label = None
        self.time_label = None
        self.board = None
        self.game_window = game_window

        self.menu_bar = tk.Menu(root)

        self.create_game_menu()
        self.create_settings_menu()
        self.create_help_menu()

        self.root.config(menu=self.menu_bar)

    def create_game_menu(self):
        """Создание меню игры."""

        menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        menu.add_command(
            label="Новая игра",
            command=self.game_window.new_game
        )

        menu.add_command(
            label="Начать заново",
            command=self.game_window.restart_game
        )

        menu.add_command(
            label="Отменить ход",
            command=self.game_window.undo_move
        )

        menu.add_separator()

        menu.add_command(
            label="Выход",
            command=self.game_window.exit_game
        )

        self.menu_bar.add_cascade(
            label="Игра",
            menu=menu
        )