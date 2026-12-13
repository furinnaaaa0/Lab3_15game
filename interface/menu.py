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

    def create_settings_menu(self):
        """Создание меню настроек."""

        settings = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        size_menu = tk.Menu(
            settings,
            tearoff=0
        )

        sizes = {
            "Маленькое (480×600)": "480x600",
            "Стандартное (560×690)": "560x690",
            "Большое (700×800)": "700x800"
        }

        for label, geometry in sizes.items():
            size_menu.add_command(
                label=label,
                command=lambda g=geometry:
                    self.game_window.change_window_size(g)
            )

        size_menu.add_command(
            label="На весь экран",
            command=self.game_window.toggle_fullscreen
        )

        settings.add_cascade(
            label="Размер окна",
            menu=size_menu
        )

        settings.add_checkbutton(
            label="Включить таймер",
            variable=self.game_window.timer_enabled,
            command=self.game_window.toggle_timer
        )

        self.menu_bar.add_cascade(
            label="Настройки",
            menu=settings
        )

    def create_help_menu(self):
        """Создание меню справки."""

        help_menu = tk.Menu(
            self.menu_bar,
            tearoff=0
        )

        help_menu.add_command(
            label="Правила игры",
            command=self.show_rules
        )

        help_menu.add_command(
            label="Об игре",
            command=self.show_about
        )

        self.menu_bar.add_cascade(
            label="Справка",
            menu=help_menu
        )

    def show_rules(self):
        """Отображение правил."""

        messagebox.showinfo(
            "Правила игры",
            "Цель игры — расположить числа от 1 до 15 "
            "по порядку.\n\n"
            "Перемещать можно только плитки, "
            "соседние с пустой ячейкой.\n\n"
            "Управление осуществляется мышью "
            "или стрелками клавиатуры."
        )

    def show_about(self):
        """Информация о программе."""

        messagebox.showinfo(
            "Об игре",
            "Fifteen Puzzle — классическая игра в пятнашки.\n\n"
            "Разработано на Python с использованием Tkinter."
        )
