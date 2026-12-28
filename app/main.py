def copy_file(command: str) -> None:
    command_parts = command.split()
    if len(command_parts) != 3:
        return

    command_name, source_name, target_name = command_parts
    if command_name != "cp" or source_name == target_name:
        return

    try:
        with (
            open(source_name, "rb") as source_file,
            open(target_name, "wb") as target_file,
        ):
            target_file.write(source_file.read())
    except FileNotFoundError:
        return
