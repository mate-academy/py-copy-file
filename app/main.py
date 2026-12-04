def copy_file(command: str) -> None:
    command_elements = command.split(" ")
    if len(command_elements) == 3:
        (
            command_name,
            source_file_name,
            destination_file_name
        ) = command_elements
        if command_name == "cp" and source_file_name != destination_file_name:
            try:
                with (
                    open(source_file_name, "r") as file_in,
                    open(destination_file_name, "w") as file_out
                ):
                    file_out.write(file_in.read())
            except FileNotFoundError:
                return
