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

    def create_interface(self):
        """Создание основных элементов окна."""

        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        # Заголовок
        header = tk.Frame(
            self.root,
            bg=self.BG
        )

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=20,
            pady=(20, 10)
        )

        tk.Label(
            header,
            text="Игра в 15",
            font=("Segoe UI", 25, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack()

        tk.Label(
            header,
            text="Расположите числа по порядку",
            font=("Segoe UI", 10),
            bg=self.BG,
            fg=self.MUTED
        ).pack(pady=(3, 0))

        # Основная панель
        self.content = tk.Frame(
            self.root,
            bg=self.PANEL
        )

        self.content.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=20,
            pady=10
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        # Панель статистики
        stats = tk.Frame(
            self.content,
            bg=self.PANEL
        )

        stats.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=15,
            pady=15
        )

        for col in range(2):
            stats.grid_columnconfigure(col, weight=1)

        tk.Label(
            stats,
            text="ХОДЫ",
            font=("Segoe UI", 9, "bold"),
            bg=self.PANEL,
            fg=self.MUTED
        ).grid(row=0, column=0)

        tk.Label(
            stats,
            text="ВРЕМЯ",
            font=("Segoe UI", 9, "bold"),
            bg=self.PANEL,
            fg=self.MUTED
        ).grid(row=0, column=1)

        self.moves_label = tk.Label(
            stats,
            text="0",
            font=("Segoe UI", 21, "bold"),
            bg=self.PANEL,
            fg=self.TEXT
        )

        self.moves_label.grid(
            row=1,
            column=0,
            pady=5
        )

        self.time_label = tk.Label(
            stats,
            text="00:00",
            font=("Segoe UI", 21, "bold"),
            bg=self.PANEL,
            fg=self.TEXT
        )

        self.time_label.grid(
            row=1,
            column=1,
            pady=5
        )
        # Игровое поле
        self.board = GameBoard(
            self.content,
            self.handle_tile_click
        )

        self.board.frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=15,
            pady=10
        )

        # Нижняя панель
        footer = tk.Frame(
            self.content,
            bg=self.PANEL
        )

        footer.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=15,
            pady=15
        )

        for col in range(2):
            footer.grid_columnconfigure(col, weight=1)

        tk.Button(
            footer,
            text="Новая игра",
            font=("Segoe UI", 10, "bold"),
            bg=self.ACCENT,
            fg="#FFFFFF",
            activebackground="#3889D8",
            relief="flat",
            cursor="hand2",
            command=self.new_game
        ).grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 5),
            ipady=9
        )

        tk.Button(
            footer,
            text="Отменить ход",
            font=("Segoe UI", 10),
            bg=self.TILE,
            fg=self.TEXT,
            activebackground="#405B7D",
            relief="flat",
            cursor="hand2",
            command=self.undo_move
        ).grid(
            row=0,
            column=1,
            sticky="ew",
            padx=(5, 0),
            ipady=9
        )

        # Подсказка по управлению
        tk.Label(
            self.root,
            text="Управление: Мышь: нажмите на соседнюю с пустой плитку  |  "
                 "Клавиатура: стрелки ← ↑ → ↓",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).grid(
            row=2,
            column=0,
            pady=(5, 15)
        )


    def update_interface(self):
        """Обновление игрового интерфейса."""

        self.board.render(self.game.board)

        self.moves_label.config(
            text=str(self.game.moves)
        )

        self.update_timer_label()

    def handle_tile_click(self, row, col):
        """Обработка нажатия на плитку мышью."""

        if self.game_finished:
            return

        try:
            if self.game.move(row, col):
                self.after_move()

        except GameError as error:
            messagebox.showwarning(
                "Ошибка перемещения",
                str(error),
                parent=self.root
            )

    def handle_key(self, event):
        """Обработка нажатий стрелок клавиатуры."""

        if self.game_finished:
            return "break"

        try:
            if self.game.move_direction(event.keysym):
                self.after_move()

        except GameError as error:
            messagebox.showwarning(
                "Ошибка перемещения",
                str(error),
                parent=self.root
            )

        return "break"

    def after_move(self):
        """Действия после успешного перемещения."""

        self.update_interface()

        if self.game.is_solved():
            self.game_finished = True
            self.stop_timer()
            self.show_victory()

    def new_game(self):
        """Запуск новой игры."""

        try:
            self.stop_timer()

            self.game.new_game()

            self.elapsed = 0
            self.game_finished = False

            self.update_interface()
            self.start_timer()

        except GameError as error:
            messagebox.showerror(
                "Ошибка игры",
                str(error),
                parent=self.root
            )

    def restart_game(self):
        """Перезапуск текущей комбинации."""

        if not self.game.initial_board:
            return

        self.stop_timer()

        self.game.restart_game()

        self.elapsed = 0
        self.game_finished = False

        self.update_interface()
        self.start_timer()

    def undo_move(self):
        """Отмена последнего хода."""

        if self.game_finished:
            return

        if self.game.undo_move():
            self.update_interface()

    def start_timer(self):
        """Запуск таймера."""

        if not self.timer_enabled.get():
            return

        if self.game_finished:
            return

        if self.timer_job is None:
            self.timer_job = self.root.after(
                1000,
                self.update_timer
            )

    def stop_timer(self):
        """Остановка таймера."""

        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    def update_timer(self):
        """Обновление времени игры."""

        self.timer_job = None

        if self.game_finished or not self.timer_enabled.get():
            return

        self.elapsed += 1

        self.update_timer_label()

        self.start_timer()

    def update_timer_label(self):
        """Отображение времени в формате ММ:СС."""

        if not self.timer_enabled.get():
            self.time_label.config(text="--:--")
            return

        minutes = self.elapsed // 60
        seconds = self.elapsed % 60

        self.time_label.config(
            text=f"{minutes:02d}:{seconds:02d}"
        )

    def toggle_timer(self):
        """Включение или отключение таймера."""

        self.stop_timer()

        self.update_timer_label()

        if self.timer_enabled.get():
            self.start_timer()

    def show_victory(self):
        """Уведомление о победе."""

        minutes = self.elapsed // 60
        seconds = self.elapsed % 60

        result = (
            "Поздравляем! Вы решили головоломку!\n\n"
            f"Количество ходов: {self.game.moves}\n"
            f"Затраченное время: {minutes:02d}:{seconds:02d}"
        )

        messagebox.showinfo(
            "Победа!",
            result,
            parent=self.root
        )

    def change_window_size(self, geometry):
        """Изменение размера окна."""

        try:
            self.root.attributes("-fullscreen", False)
            self.fullscreen = False

            self.root.geometry(geometry)

        except tk.TclError as error:
            messagebox.showwarning(
                "Настройки",
                f"Не удалось изменить размер окна:\n{error}",
                parent=self.root
            )

    def toggle_fullscreen(self):
        """Переключение полноэкранного режима."""

        self.fullscreen = not self.fullscreen

        try:
            self.root.attributes(
                "-fullscreen",
                self.fullscreen
            )

        except tk.TclError:
            self.fullscreen = False

    def exit_game(self):
        """Завершение работы приложения."""

        if messagebox.askyesno(
                "Выход",
                "Вы действительно хотите выйти из игры?",
                parent=self.root
        ):
            self.stop_timer()
            self.root.destroy()

    def handle_exception(self, exception_type, value, traceback):
        """Обработка непредвиденных ошибок Tkinter."""

        import traceback as traceback_module

        traceback_module.print_exception(
            exception_type,
            value,
            traceback
        )

        messagebox.showerror(
            "Ошибка приложения",
            "Произошла непредвиденная ошибка.\n"
            "Подробности записаны в консоль.",
            parent=self.root
        )

    def run(self):
        self.root.mainloop()