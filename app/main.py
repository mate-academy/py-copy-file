def copy_file(cp: str) -> None:
    com_list = cp.split()
    if len(com_list) != 3:
        return
    command, file_to_copy, new_file = com_list
    if command != "cp" or file_to_copy == new_file:
        return
    try:
        with open(file_to_copy, "r") as file_1, open(new_file, "w") as file_2:
            file_2.write(file_1.read())
    except FileNotFoundError:
        return
