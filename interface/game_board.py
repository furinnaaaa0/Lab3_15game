import tkinter as tk


class GameBoard:
    """Графическое представление игрового поля."""

    SIZE = 4

    BG = "#101827"
    TILE = "#30445F"
    TILE_HOVER = "#405B7D"
    TEXT = "#F1F5F9"
    EMPTY = "#111D2D"

    def __init__(self, parent, on_tile_click):
        self.parent = parent
        self.on_tile_click = on_tile_click

        self.frame = tk.Frame(
            parent,
            bg=self.BG
        )

        self.buttons = []

        for row in range(self.SIZE):
            self.frame.grid_rowconfigure(
                row,
                weight=1,
                uniform="tiles"
            )

            self.frame.grid_columnconfigure(
                row,
                weight=1,
                uniform="tiles"
            )

        self.create_tiles()

    def create_tiles(self):
        """Создание кнопок игрового поля."""

        for row in range(self.SIZE):
            button_row = []

            for col in range(self.SIZE):
                button = tk.Button(
                    self.frame,
                    text="",
                    font=("Segoe UI", 22, "bold"),
                    bg=self.TILE,
                    fg=self.TEXT,
                    activebackground=self.TILE_HOVER,
                    activeforeground=self.TEXT,
                    relief="flat",
                    bd=0,
                    cursor="hand2",
                    command=lambda r=row, c=col:
                        self.on_tile_click(r, c)
                )

                button.grid(
                    row=row,
                    column=col,
                    sticky="nsew",
                    padx=3,
                    pady=3
                )

                button_row.append(button)

            self.buttons.append(button_row)

    def render(self, board):
        """Обновление отображения плиток."""

        for row in range(self.SIZE):
            for col in range(self.SIZE):

                value = board[row][col]
                button = self.buttons[row][col]

                if value == 0:
                    button.config(
                        text="",
                        bg=self.EMPTY,
                        state="disabled",
                        cursor="arrow"
                    )
                else:
                    button.config(
                        text=str(value),
                        bg=self.TILE,
                        fg=self.TEXT,
                        state="normal",
                        cursor="hand2"
                    )

    def pack(self, **kwargs):
        """Размещение игрового поля."""

        self.frame.pack(**kwargs)
