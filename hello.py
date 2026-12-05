import sys

from rich.console import Console
from rich.table import Table


def is_venv_active() -> bool:
    return sys.prefix != sys.base_prefix


def main() -> None:
    console = Console()

    specjalisci = [
        ("Anna Nowak", "Terapia poznawczo-behawioralna", "200"),
        ("Piotr Wisniewski", "Terapia par", "180"),
        ("Maria Zielinska", "Psychoterapia psychodynamiczna", "220"),
    ]

    table = Table(title="Specjalisci - Konsultacje psychologiczne (lab 1)")
    table.add_column("Imie i nazwisko", style="cyan")
    table.add_column("Specjalizacja", style="magenta")
    table.add_column("Cena (PLN)", justify="right", style="green")

    for imie, specjalizacja, cena in specjalisci:
        table.add_row(imie, specjalizacja, cena)

    console.print(table)
    console.print(f"Liczba specjalistow: {len(specjalisci)}")

    if is_venv_active():
        console.print("[bold green]Wirtualne srodowisko (venv) jest aktywne.[/bold green]")
    else:
        console.print("[bold red]Wirtualne srodowisko (venv) NIE jest aktywne.[/bold red]")


if __name__ == "__main__":
    main()
