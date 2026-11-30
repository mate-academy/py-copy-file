def copy_file(command: str) -> None:
    command_parts = command.split()

    if len(command_parts) != 3:
        return

    operation, source_file, destination_file = command_parts

    if operation != "cp":
        return

    if source_file == destination_file:
        return

    try:
        with open(source_file, "r") as file_in:
            with open(destination_file, "w") as file_out:
                file_out.write(file_in.read())

    except FileNotFoundError:
        return
