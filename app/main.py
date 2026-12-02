from shutil import SameFileError, copyfile


def copy_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "cp":
        return

    _, source, destination = parts
    if source == destination:
        return

    try:
        copyfile(source, destination)
    except (FileNotFoundError, SameFileError):
        return
