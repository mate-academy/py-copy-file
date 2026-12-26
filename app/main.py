import os


def copy_file(source_path: str) -> str:
    directory, filename = os.path.split(source_path)
    name, extension = os.path.splitext(filename)
    destination_path = os.path.join(
        directory, f"{name}_copy{extension}"
    )
    with open(source_path, "rb") as source:
        content = source.read()
    with open(destination_path, "wb") as destination:
        destination.write(content)
    return destination_path
