import os


def copy_file(command: str) -> None:
    command_parts = command.split()

    if len(command_parts) != 3:
        return

    command_name, source_file_name, new_file_name = command_parts

    if (
            command_name != "cp"
            or source_file_name == new_file_name
            or not os.path.isfile(source_file_name)
    ):
        return

    with (
        open(source_file_name, "r") as source_file,
        open(new_file_name, "w") as new_file
    ):
        new_file.write(source_file.read())
