#!/usr/bin/env python3
import argparse
from rich.console import Console
import manager
import json
console = Console()

import typer
from typing_extensions import Annotated


def main(operation: Annotated[str, typer.Option("-o", help="Function to perform (add/subtract)")] = "view",
         interest: Annotated[int, typer.Option("-i",help="Interest value to add or subtract")] = 0,
         base: Annotated[int, typer.Option("-b",help="Base value to add or subtract")] = 0,
         verbose: Annotated[bool, typer.Option("-v", "--verbose", help="Enable verbose output")] = False
         ):
    """
    A simple CLI application to manage pushup counts with base and interest values.

    Args:
        i (int): The interest value to add or subtract.
        b (int): The base value to add or subtract.
    """
    # console.print(f"Interest value: [bold blue]{interest}[/bold blue]")
    # console.print(f"Base value: [bold green]{base}[/bold green]")
    # console.print(f"Operation: [bold yellow]{operation}[/bold yellow]")
    # console.print(f"Verbose mode: [bold magenta]{verbose}[/bold magenta]")
    #
    # # Here you would call your operation functions, e.g.:
    # # result = operation(i, type="interest", add=True)
    # # console.print(result)
    #
    # # Example of a simple message
    # console.print("[bold yellow]Operation completed successfully![/bold yellow]")
    pm = manager.PushupManager()
    handle_cli(pm, operation, interest, base, verbose)

def print_stats(db):
    """
    Print the current stats from the database.
    """
    console.print("[bold green]Current Pushup Stats:[/bold green]")
    console.print(f"Base: [bold blue]{db.get('base', 0)}[/bold blue] Interest: [bold blue]{db.get('interest', 0)}[/bold blue]")
    console.print(f"Total: [bold yellow]{db.get('interest', 0) + db.get('base')}[/bold yellow]")

def handle_cli(pm, operation="view", interest=0, base=0, verbose=False):
    db = pm.db
    if operation == "view":
        print_stats(db)
        return

    elif operation == "compute_interest":
        console.print(f"[bold green]{pm.handle_interest()}[/bold green]")
        print_stats(db)
        return

    else:
        if operation not in ["add", "sub"]:
            console.print("[yellow]Error: Invalid operation. Use 'add' or 'subtract'.[/yellow]")
            return

        elif (interest == 0 and base == 0):
            console.print("[yellow]Error: At least one of interest or base must be provided.[/yellow]")
            return
        elif (interest != 0 and base != 0):
            console.print("[yellow]Error: User can not provide two payment types! [/yellow]")
            return



    if interest > 0:
        console.print(pm.get_calculation("interest", interest, operation))
        ans = console.input("[bold yellow]Are you sure you want to proceed? (y/n): [/bold yellow]")
        if ans.lower() != 'y':
            console.print("[red]Operation cancelled.[/red]")
            return
        result = pm.operation(interest, typ="interest", add=operation == "add")
    else:
        console.print(pm.get_calculation("base", base, operation))
        ans = console.input("[bold yellow]Are you sure you want to proceed? (y/n): [/bold yellow]")
        if ans.lower() != 'y':
            console.print("[red]Operation cancelled.[/red]")
            return
        result = pm.operation(base, typ="base", add=operation == "add")

    console.print(result)

    """
    Handle the command line interface for the pushup manager.
    """

if __name__ == "__main__":
    typer.run(main)