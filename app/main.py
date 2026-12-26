import os
import shlex


def copy_file(command: str) -> None:
    parts = shlex.split(command)
    if len(parts) != 3 or parts[0] != "cp":
        return
    source_path, destination_path = parts[1], parts[2]
    if not os.path.isfile(source_path):
        return
    if os.path.basename(source_path) == os.path.basename(
        destination_path
    ):
        return
    if os.path.isdir(destination_path):
        destination_path = os.path.join(
            destination_path, os.path.basename(source_path)
        )
    with open(source_path, "rb") as source:
        content = source.read()
    with open(destination_path, "wb") as destination:
        destination.write(content)
