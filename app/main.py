import os


def copy_file(command: str) -> None:
    splitted_command = command.split()
    if (
        any(command)
        and len(splitted_command) == 3
        and splitted_command[0] == "cp"
    ):
        names = command.split()[1:]

        if names[0] != names[1] and os.path.isfile(names[0]):
            with open(names[0], "r") as file_in, open(
                names[1], "w"
            ) as file_out:
                file_out.write(file_in.read())
