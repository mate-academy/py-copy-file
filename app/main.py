def copy_file(command: str) -> None:
    parts = command.split()

    if len(parts) != 3 or parts[0] != "cp":
        return

    _, source_name, destination_name = parts

    if source_name == destination_name:
        return

    try:
        with (
            open(source_name, "r") as file_in,
            open(destination_name, "w") as file_out,
        ):
            file_out.write(file_in.read())
    except FileNotFoundError:
        return
