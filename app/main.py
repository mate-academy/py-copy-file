from pathlib import Path


def copy_file(command: str) -> None:
    params = command.split()
    if len(params) != 3:
        return

    cmd, src, dst = params

    if cmd != "cp" or src == dst:
        return

    if not Path(src).is_file():
        return

    with open(src, "r") as file_in, open(dst, "w") as file_out:
        for line in file_in:
            file_out.write(line)
