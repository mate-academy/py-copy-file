import os


def copy_file(command: str) -> None:
    args = command.split()
    if len(args) != 3:
        return
    cmd, from_file, to_file = args
    if cmd != "cp" or from_file == to_file or not os.path.exists(from_file):
        return
    with open(from_file, "r") as file_in, open(to_file, "w") as file_out:
        file_out.write(file_in.read())
