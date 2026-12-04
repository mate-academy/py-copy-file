from pathlib import Path


def copy_file(command: str) -> None:
    command_list = command.split(" ")
    if len(command_list) != 3:
        return

    command_to_do, file_in_str, file_out_str = (
        command_list[0], command_list[1], command_list[2])
    if not Path(file_in_str).exists():
        return

    if (command_to_do != "cp"
            or file_in_str == file_out_str):
        return
    with (open(file_in_str, "r") as file_in,
          open(file_out_str, "w") as file_out):
        for line in file_in:
            file_out.write(line)
