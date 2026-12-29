def copy_file(command: str) -> None:
    text = command.split()
    if len(text) != 3:
        return
    if text[0] != "cp":
        return
    source_file = text[1]
    destination_file = text[2]
    if source_file == destination_file:
        return

    try:
        with open(source_file, "r") as file_in:
            content = file_in.read()
    except FileNotFoundError:
        return

    with open(destination_file, "w") as file_out:
        file_out.write(content)
