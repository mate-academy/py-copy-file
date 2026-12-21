def copy_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "cp" or parts[1] == parts[2]:
        return

    with (
        open(parts[1], "r", encoding="utf-8") as file_in,
        open(parts[2], "w", encoding="utf-8") as file_out,
    ):
        file_out.write(file_in.read())
