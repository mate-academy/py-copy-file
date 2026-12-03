def copy_file(command: str) -> None:
    words = command.split()
    if len(words) != 3 or words[0] != "cp":
        return
    if words[1] == words[2]:
        return
    try:
        with open(words[1], "r") as old_file:
            line = old_file.read()
            with open(words[2], "w") as new_file:
                new_file.write(line)
        return
    except FileNotFoundError:
        return
