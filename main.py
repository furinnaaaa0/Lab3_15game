from interface.window import GameWindow


def main():
    try:
        app = GameWindow()
        app.run()
    except Exception as error:
        print(f"Произошла критическая ошибка: {error}")


if __name__ == "__main__":
    main()