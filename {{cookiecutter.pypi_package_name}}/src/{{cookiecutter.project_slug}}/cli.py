"""Console script for {{cookiecutter.project_slug}}."""

import typer
from rich.console import Console
# from {{cookiecutter.project_slug}} import utils


app = typer.Typer(help="{{cookiecutter.project_short_description}}")
console = Console()


@app.command(name: str = "world")
def main():
    """Console script for {{cookiecutter.project_slug}}."""
    console.print(f"Hello {name}")
    console.print("Replace this message by putting your code into "
               "{{cookiecutter.project_slug}}.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    # utils.do_something_useful()


if __name__ == "__main__":
    app()
