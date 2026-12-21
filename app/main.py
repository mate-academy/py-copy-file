def copy_file(command : str) -> None:
    print(command)
    if len(command)>3 and len(command[3:].split(" ")) == 2 and command[:2] == "cp" :
        file_in , file_out = command[3:].split(" ")
        try:
            with open(file_in, "r") as file_in, \
                    open(file_out, "w") as file_out:
                for line_to_copy in file_in.readlines():
                    file_out.write(line_to_copy)
        except FileNotFoundError:
            return None
        file_out.close()
        file_in.close()
    else:
        return None
