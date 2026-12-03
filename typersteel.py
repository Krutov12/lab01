import typer

# CLI собран на Typer: аргумент name обязателен, фамилия и --formal нет.

def main(
    name: str,
    lastname: str = typer.Option("", help="Фамилия пользователя."),
    formal: bool = typer.Option(False, "--formal", "-f", help="Использовать формальное приветствие."),
):
    """
    Говорит "Привет" пользователю, опционально используя фамилию и формальный стиль.
    """
    # greeting-style: default is informal, formal via -f
    if formal:
        print(f"Добрый день, {name} {lastname}!")
    else:
        print(f'Привет, {name}!')

if __name__ == "__main__":
    typer.run(main)
