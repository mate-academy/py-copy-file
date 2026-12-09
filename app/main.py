def copy_file(command: str) -> None:
    try:
        command_parts = command.split(" ")
        if (len(command_parts) != 3
                or command_parts[0] != "cp"
                or command_parts[1] == command_parts[2]):
            return
        source_file = command_parts[1]
        destination_file = command_parts[2]
        with (open(source_file, "r") as file_in,
                open(destination_file, "w") as file_out):
            file_out.write(file_in.read())
            file_in.close()
            file_out.close()
    except FileNotFoundError:
        return
