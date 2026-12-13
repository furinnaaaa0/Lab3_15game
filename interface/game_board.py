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
