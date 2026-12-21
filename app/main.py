def copy_file(command: str) -> None:
    data = command.split(" ")

    if len(data) != 3 or data[0] != "cp" or data[1] == data[2]:
        return

    try:
        with open(data[1], "r") as file_in, open(data[2], "w") as file_out:
            file_out.write(file_in.read())
    except FileNotFoundError:
        return
