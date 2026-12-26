from pathlib import Path


def copy_file(command: str) -> None:
    command = command.split()
    if len(command) == 3 and command[1] != command[2] and command[0] == "cp":
        if Path(command[1]).exists():
            with (open(command[1], "r") as file_in,
                  open(command[2], "w") as file_out):
                file_out.write(file_in.read())
