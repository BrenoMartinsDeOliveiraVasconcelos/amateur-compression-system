def console(msg_type: int, text: str, is_debug: bool = False):
    types = ["INFO", "WARNING", "ERROR", "CRITICAL"]

    output_text = f"[{types[msg_type]}] {text}"

    if is_debug:
        output_text = "[DEBUG] " + output_text

    print(output_text)


def debug_console(msg_type: int, text: str, is_debug: bool):
    if is_debug:
        console(msg_type, text, is_debug)
    else:
        return


def arrange(bo: bytes, debug_mode: bool = False) -> list[tuple]:
    occourences = 0
    old_byte = b''
    current_byte = b''
    occourence_list = []
    index = 0

    for byte in bo:
        debug_console(0, f"binary {byte}", debug_mode)

        occourences += 1
        old_byte = current_byte if index > 0 else byte
        current_byte = byte

        if old_byte != current_byte:
            occourence_list.append((occourences, old_byte))
            occourences = 0

        index += 1


    return occourence_list


if __name__=='__main__':
    print("Let's test!'")
    print(arrange(b'00010111110', True))

