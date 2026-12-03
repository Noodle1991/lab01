import typer
from rich.console import Console

console = Console()


def main(
    name: str,
    lastname: str = typer.Option("", help="Фамилия пользователя."),
    formal: bool = typer.Option(
        False, "--formal", "-f",
        help="Использовать формальное приветствие."
    ),
):
    if formal:
        console.print(f"Добрый день, {name} {lastname}!".strip(), style="blue")
    else:
        console.print(f"Привет, {name}!", style="green")


if __name__ == "__main__":
    typer.run(main)
