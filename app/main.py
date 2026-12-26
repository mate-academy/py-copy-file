import os
import sys


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: cp <source> <destination>")
        return
    source_path, destination_path = sys.argv[1], sys.argv[2]
    if os.path.isdir(destination_path):
        destination_path = os.path.join(
            destination_path, os.path.basename(source_path)
        )
    with open(source_path, "rb") as source:
        content = source.read()
    with open(destination_path, "wb") as destination:
        destination.write(content)


if __name__ == "__main__":
    main()
