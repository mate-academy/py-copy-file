import os


def copy_file(command: str) -> None:
    """Copy a file"""
    try:
        command_name, file_in, file_out = command.split()
    except ValueError:
        return
    if (
        command_name == "cp"
        and file_in != file_out
        and os.path.isfile(file_in)
    ):
        with open(file_in, "r") as file_in, open(file_out, "w") as file_out:
            file_out.write(file_in.read())
    return
