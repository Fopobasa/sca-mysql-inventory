"""Локальная сводка версий клиентских библиотек MySQL."""
from importlib.metadata import version
from pathlib import Path

from platformdirs import user_cache_path
from tabulate import tabulate

import click
from colorama import Fore, Style
from jinja2 import Environment
from packaging.version import Version
from pymysql.constants import FIELD_TYPE


@click.command()
@click.option("--output", type=click.Path(path_type=Path), default=Path("inventory.html"))
@click.option("--table", is_flag=True, help="Показать версии в терминале.")
@click.option("--cache", is_flag=True, help="Сохранить HTML в кэше пользователя.")
def main(output, table, cache):
    """Сохранить HTML со списком библиотек и известных драйверу типов полей."""
    rows = [(name, str(Version(version(name)))) for name in
            ("click", "colorama", "packaging", "PyMySQL", "Jinja2", "MarkupSafe")]
    if table:
        click.echo(tabulate(rows, headers=("Пакет", "Версия")))
    if cache:
        output = user_cache_path("mysql-inventory") / output.name
        output.parent.mkdir(parents=True, exist_ok=True)
    fields = sorted(name for name, value in vars(FIELD_TYPE).items()
                    if name.isupper() and isinstance(value, int))
    template = Environment(autoescape=True).from_string(
        '<!doctype html><meta charset="utf-8"><title>MySQL client inventory</title>'
        '<h1>Клиент MySQL</h1><table>{% for name, ver in rows %}'
        '<tr><td>{{ name }}</td><td>{{ ver }}</td></tr>{% endfor %}</table>'
        '<p>Типы полей: {{ fields|join(", ") }}</p>'
    )
    output.write_text(template.render(rows=rows, fields=fields), encoding="utf-8")
    click.echo(f"{Fore.GREEN}Сохранено: {output}{Style.RESET_ALL}")


if __name__ == "__main__":
    main()
