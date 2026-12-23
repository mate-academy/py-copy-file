def copy_file(command: str) -> None:
    parts = command.split()

    if len(parts) != 3 or parts[0] != "cp":
        return

    _, source_file_name, target_file_name = parts

    if source_file_name == target_file_name:
        return

    try:
        with open(source_file_name, "r") as source_file, \
                open(target_file_name, "w") as target_file:
            target_file.write(source_file.read())

    except FileNotFoundError:
        return


if __name__ == "__main__":
    pass
