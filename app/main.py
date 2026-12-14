def copy_file(command: str) -> None:
    split_parts = command.split()
    if (
            len(split_parts) != 3
            or split_parts[0] != "cp"
            or split_parts[1] == split_parts[2]
    ):
        return
    try:
        with (open(split_parts[1], "r") as file_in,
              open(split_parts[2], "w") as file_out):
            file_out.write(file_in.read())
    except FileNotFoundError:
        pass
