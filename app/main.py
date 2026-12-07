def copy_file(command_line : str) -> None:
    command_args = command_line.split()
    if len(command_args) < 3:
        print("Invalid command. Usage: cp <source_file> <destination_file>")
        return
    command = command_args[0]
    if command.lower() == "cp":
        source_file = command_args[1]
        destination_file = command_args[2]
        if source_file == destination_file:
            print("Source and destination files cannot be the same.")
            return
        try:
            with open(source_file, "r") as source:
                with open(destination_file, "w") as destination:
                    destination.write(source.read())
        except FileNotFoundError:
            print(f"File {source_file} not found.")
