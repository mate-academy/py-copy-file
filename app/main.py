def copy_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3:
        return
    operation_file, source_file, destination_file = parts

    if operation_file != "cp":
        return
    if source_file == destination_file:
        return

    try:
        with (
            open(source_file, "r") as file_object_in,
            open(destination_file, "w") as file_object_out
        ):
            content = file_object_in.read()
            file_object_out.write(content)
    except FileNotFoundError:
        return
