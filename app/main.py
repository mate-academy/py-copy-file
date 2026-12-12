def copy_file(
    command: str,
) -> None:
    cut_command = command.split(" ")

    if (
        len(cut_command) != 3
        or cut_command[0] != "cp"
    ):
        return

    _, file_name, new_file_name = cut_command

    if file_name == new_file_name:
        return

    try:
        with (
            open(file_name, "r") as file,
            open(new_file_name, "w") as new_file
        ):
            new_file.write(file.read())

    except FileNotFoundError:
        return
