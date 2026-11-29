from pathlib import Path


def copy_file(command: str) -> None:

    """Kopiuje zawartość pliku źródłowego do docelowego"""

    if "cp" not in command:
        return "Nie ma możliwości kopiowania"

    str_list = command.split()

    try:
        source_file = str_list[1]
        target_file = str_list[2]
    except IndexError:
        return "Brakuje nazwy pliku docelowego"

    zrodlo = Path(source_file)

    if not zrodlo.is_file():
        return "Plik żródłowy nie istnieje"

    if source_file == target_file:
        return "Pliki maja te same nazwy"

    with (
        open(source_file, "r", encoding="utf-8") as file_in,
        open(target_file, "w", encoding="utf-8") as file_out,
    ):
        file_out.write(file_in.read())

    return "Kopiowanie zakończyło się sukcesem"
