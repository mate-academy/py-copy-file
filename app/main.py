def copy_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3:
        return
    operation, source_file, new_file = parts
    if source_file == new_file:
        return
    if operation != "cp":
        return
    try:
        with open(source_file, "r") as file_in, open(new_file, "w")as file_out:
            content = file_in.read()
            file_out.write(content)
    except FileNotFoundError:
        return
