"""Key conversion module — translates pynput key events to readable text."""

from pynput.keyboard import Key

FILTERED_KEYS = {
    Key.alt_l, Key.alt_r, Key.alt_gr,
    Key.ctrl_l, Key.ctrl_r,
    Key.shift, Key.shift_l, Key.shift_r,
    Key.cmd, Key.cmd_l, Key.cmd_r,
    Key.caps_lock, Key.num_lock, Key.scroll_lock,
    Key.menu, Key.print_screen, Key.pause,
    Key.insert, Key.delete,
    Key.home, Key.end, Key.page_up, Key.page_down,
    Key.up, Key.down, Key.left, Key.right,
    Key.f1, Key.f2, Key.f3, Key.f4,
    Key.f5, Key.f6, Key.f7, Key.f8,
    Key.f9, Key.f10, Key.f11, Key.f12,
}

SPECIAL_KEY_MAP = {
    Key.space: " ",
    Key.enter: "\n",
    Key.tab: "\t",
}


def key_to_char(key):
    """Convert a pynput key event to a character string.

    Returns:
        str | None: The character representation, or None if the key
        should be filtered out (modifier keys, function keys, etc.).
    """
    if key in FILTERED_KEYS:
        return None

    mapped = SPECIAL_KEY_MAP.get(key)
    if mapped is not None:
        return mapped

    if key == Key.backspace:
        return "BACKSPACE"

    try:
        if hasattr(key, "vk") and key.vk is not None:
            if 96 <= key.vk <= 105:
                return chr(key.vk - 48)
            if key.vk == 110:
                return "."
        if hasattr(key, "char") and key.char is not None:
            return key.char
    except AttributeError:
        pass

    return None
