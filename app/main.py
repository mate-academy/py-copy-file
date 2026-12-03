def copy_file(command: str) -> None:
    _, source_name, destination_name = command.split()

    if source_name == destination_name:
        return

    with (
        open(source_name, "r") as file_in,
        open(destination_name, "w") as file_out,
    ):
        file_out.write(file_in.read())
