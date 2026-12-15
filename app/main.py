import os


def copy_file(command: str) -> None:
    splitted_command = command.split()
    if (
        any(command)
        and len(splitted_command) == 3
        and splitted_command[0] == "cp"
    ):
        src_dest_names = splitted_command[1:]

        if (
            src_dest_names[0] != src_dest_names[1]
            and os.path.isfile(src_dest_names[0])
        ):
            with open(src_dest_names[0], "r") as file_in, open(
                src_dest_names[1], "w"
            ) as file_out:
                file_out.write(file_in.read())
