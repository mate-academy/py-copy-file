def copy_file(command : str) -> None:
    try:
        debut , write_from , write_to = command.split()
    except ValueError:
        return None
    if debut == "cp" and write_from and write_to and write_from != write_to :
        try:
            with open(write_from, "r") as write_from, \
                    open(write_to, "w") as write_to:
                for line_to_copy in write_from.readlines():
                    write_to.write(line_to_copy)
        except FileNotFoundError:
            return None
        write_from.close()
        write_to.close()
    else:
        return None
