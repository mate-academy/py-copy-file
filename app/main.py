def copy_file(command: str) -> None:
    _, source_file, destination_file = command.split()

    if source_file == destination_file:
        return

    with open(source_file, "r") as file_in:
        content = file_in.read()

    with open(destination_file, "w") as file_out:
        file_out.write(content)
