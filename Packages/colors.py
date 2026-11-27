RESET = "\033[0m"
END = RESET

BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"
UNDERLINE = "\033[4m"
BLINK = "\033[5m"
REVERSE = "\033[7m"
HIDDEN = "\033[8m"
STRIKETHROUGH = "\033[9m"

NORMAL = "\033[22m"
NO_ITALIC = "\033[23m"
NO_UNDERLINE = "\033[24m"
NO_BLINK = "\033[25m"
NO_REVERSE = "\033[27m"
NO_HIDDEN = "\033[28m"
NO_STRIKETHROUGH = "\033[29m"

BLACK = "\033[30m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

BRIGHT_BLACK = "\033[90m"
BRIGHT_RED = "\033[91m"
BRIGHT_GREEN = "\033[92m"
BRIGHT_YELLOW = "\033[93m"
BRIGHT_BLUE = "\033[94m"
BRIGHT_MAGENTA = "\033[95m"
BRIGHT_CYAN = "\033[96m"
BRIGHT_WHITE = "\033[97m"

GRAY = BRIGHT_BLACK
GREY = GRAY
SILVER = BRIGHT_WHITE

BG_BLACK = "\033[40m"
BG_RED = "\033[41m"
BG_GREEN = "\033[42m"
BG_YELLOW = "\033[43m"
BG_BLUE = "\033[44m"
BG_MAGENTA = "\033[45m"
BG_CYAN = "\033[46m"
BG_WHITE = "\033[47m"

BG_BRIGHT_BLACK = "\033[100m"
BG_BRIGHT_RED = "\033[101m"
BG_BRIGHT_GREEN = "\033[102m"
BG_BRIGHT_YELLOW = "\033[103m"
BG_BRIGHT_BLUE = "\033[104m"
BG_BRIGHT_MAGENTA = "\033[105m"
BG_BRIGHT_CYAN = "\033[106m"
BG_BRIGHT_WHITE = "\033[107m"

BG_GRAY = BG_BRIGHT_BLACK
BG_GREY = BG_GRAY

def color256(index: int) -> str:
    """Return a 256-color foreground ANSI code."""
    if not 0 <= index <= 255:
        raise ValueError("Color index must be between 0 and 255")

    return f"\033[38;5;{index}m"


def bg256(index: int) -> str:
    """Return a 256-color background ANSI code."""
    if not 0 <= index <= 255:
        raise ValueError("Color index must be between 0 and 255")

    return f"\033[48;5;{index}m"


def rgb(r: int, g: int, b: int) -> str:
    """Create a truecolor foreground."""
    _validate_rgb(r, g, b)
    return f"\033[38;2;{r};{g};{b}m"


def bg_rgb(r: int, g: int, b: int) -> str:
    """Create a truecolor background."""
    _validate_rgb(r, g, b)
    return f"\033[48;2;{r};{g};{b}m"


def _validate_rgb(r, g, b):
    for value in (r, g, b):
        if not isinstance(value, int) or not 0 <= value <= 255:
            raise ValueError("RGB values must be integers from 0 to 255")



def hex_color(value: str) -> str:
    """Convert HEX color to ANSI foreground."""
    value = value.strip().lstrip("#")

    if len(value) == 3:
        value = "".join(char * 2 for char in value)

    if len(value) != 6:
        raise ValueError("HEX must have 3 or 6 characters")

    try:
        r = int(value[0:2], 16)
        g = int(value[2:4], 16)
        b = int(value[4:6], 16)
    except ValueError:
        raise ValueError("Invalid HEX color")

    return rgb(r, g, b)


def bg_hex(value: str) -> str:
    """Convert HEX color to ANSI background."""
    value = value.strip().lstrip("#")

    if len(value) == 3:
        value = "".join(char * 2 for char in value)

    if len(value) != 6:
        raise ValueError("HEX must have 3 or 6 characters")

    try:
        r = int(value[0:2], 16)
        g = int(value[2:4], 16)
        b = int(value[4:6], 16)
    except ValueError:
        raise ValueError("Invalid HEX color")

    return bg_rgb(r, g, b)


COLORS = {
    # Reds
    "crimson": "#DC143C",
    "ruby": "#E0115F",
    "scarlet": "#FF2400",
    "tomato": "#FF6347",
    "salmon": "#FA8072",
    "coral": "#FF7F50",
    "rose": "#FF007F",
    "firebrick": "#B22222",

    # Oranges
    "orange": "#FFA500",
    "dark_orange": "#FF8C00",
    "amber": "#FFBF00",
    "tangerine": "#F28500",
    "peach": "#FFCBA4",
    "burnt_orange": "#CC5500",

    # Yellows
    "gold": "#FFD700",
    "lemon": "#FFF44F",
    "mustard": "#FFDB58",
    "sunflower": "#FFC512",
    "cream": "#FFFDD0",

    # Greens
    "lime": "#00FF00",
    "lime_green": "#32CD32",
    "emerald": "#50C878",
    "mint": "#98FF98",
    "forest": "#228B22",
    "olive": "#808000",
    "sage": "#BCB88A",
    "jade": "#00A86B",
    "teal_green": "#008080",
    "neon_green": "#39FF14",

    # Blues
    "sky": "#87CEEB",
    "azure": "#007FFF",
    "royal_blue": "#4169E1",
    "navy": "#000080",
    "midnight": "#191970",
    "cobalt": "#0047AB",
    "sapphire": "#0F52BA",
    "ice_blue": "#D6F1FF",
    "electric_blue": "#7DF9FF",

    # Cyans
    "cyan": "#00FFFF",
    "aqua": "#00FFFF",
    "turquoise": "#40E0D0",
    "teal": "#008080",
    "mint_blue": "#AAF0D1",

    # Purples
    "purple": "#800080",
    "violet": "#8F00FF",
    "lavender": "#E6E6FA",
    "indigo": "#4B0082",
    "plum": "#8E4585",
    "amethyst": "#9966CC",
    "grape": "#6F2DA8",
    "royal_purple": "#7851A9",

    # Pinks
    "pink": "#FFC0CB",
    "hot_pink": "#FF69B4",
    "magenta": "#FF00FF",
    "fuchsia": "#FF00FF",
    "bubblegum": "#FF85C1",
    "dusty_rose": "#DCAE96",

    # Browns
    "brown": "#A52A2A",
    "chocolate": "#D2691E",
    "coffee": "#6F4E37",
    "bronze": "#CD7F32",
    "copper": "#B87333",
    "caramel": "#C68E17",

    # Grays
    "black": "#000000",
    "charcoal": "#36454F",
    "slate": "#708090",
    "gray": "#808080",
    "grey": "#808080",
    "silver": "#C0C0C0",
    "light_gray": "#D3D3D3",
    "white": "#FFFFFF",
    "snow": "#FFFAFA",
    "ivory": "#FFFFF0",
}


def named(name: str) -> str:
    """Get ANSI color from COLORS dictionary."""
    try:
        return hex_color(COLORS[name.lower()])
    except KeyError:
        raise KeyError(f"Unknown color: {name}")

def brighten(r: int, g: int, b: int, amount: float = 0.35) -> tuple:
    """
    Brighten RGB colors.
    amount: 0.0 = original, 1.0 = white
    """
    if not 0 <= amount <= 1:
        raise ValueError("amount must be between 0 and 1")

    r = int(r + (255 - r) * amount)
    g = int(g + (255 - g) * amount)
    b = int(b + (255 - b) * amount)

    return r, g, b

def gradient(
    text: str,
    start: tuple,
    end: tuple,
    bright: bool = False,
    brightness: float = 0.35
) -> str:
    """Apply an RGB gradient to text, with optional brightness."""

    if not text:
        return ""

    result = []
    length = max(len(text) - 1, 1)

    for i, char in enumerate(text):
        ratio = i / length

        r = int(start[0] + (end[0] - start[0]) * ratio)
        g = int(start[1] + (end[1] - start[1]) * ratio)
        b = int(start[2] + (end[2] - start[2]) * ratio)

        if bright:
            r, g, b = brighten(r, g, b, brightness)

        result.append(f"{rgb(r, g, b)}{char}")

    return "".join(result) + RESET

def paint(text: str, color: str, style: str = "") -> str:
    """Apply color and optional style to text."""
    return f"{style}{color}{text}{RESET}"


def success(text: str) -> str:
    return paint(text, BRIGHT_GREEN, BOLD)


def error(text: str) -> str:
    return paint(text, BRIGHT_RED, BOLD)


def warning(text: str) -> str:
    return paint(text, BRIGHT_YELLOW, BOLD)


def info(text: str) -> str:
    return paint(text, BRIGHT_CYAN)


def debug(text: str) -> str:
    return paint(text, GRAY)


def critical(text: str) -> str:
    return paint(text, BG_RED, BOLD)

THEMES = {
    "kml": {
        "primary": hex_color("#F5C400"),
        "secondary": hex_color("#FFD84D"),
        "accent": hex_color("#FFFFFF"),
        "background": bg_hex("#111111"),
    },

    "cyberpunk": {
        "primary": hex_color("#FF00FF"),
        "secondary": hex_color("#00FFFF"),
        "accent": hex_color("#39FF14"),
        "background": bg_hex("#0A0014"),
    },

    "matrix": {
        "primary": hex_color("#00FF41"),
        "secondary": hex_color("#008F11"),
        "accent": hex_color("#CCFFCC"),
        "background": bg_hex("#000000"),
    },

    "ocean": {
        "primary": hex_color("#0077B6"),
        "secondary": hex_color("#00B4D8"),
        "accent": hex_color("#90E0EF"),
        "background": bg_hex("#03045E"),
    },

    "sunset": {
        "primary": hex_color("#FF4500"),
        "secondary": hex_color("#FF8C00"),
        "accent": hex_color("#FFD700"),
        "background": bg_hex("#2B0A3D"),
    },

    "forest": {
        "primary": hex_color("#228B22"),
        "secondary": hex_color("#50C878"),
        "accent": hex_color("#BCB88A"),
        "background": bg_hex("#0B1D0B"),
    },

    "dracula": {
        "primary": hex_color("#BD93F9"),
        "secondary": hex_color("#FF79C6"),
        "accent": hex_color("#8BE9FD"),
        "background": bg_hex("#282A36"),
    },

    "monochrome": {
        "primary": hex_color("#FFFFFF"),
        "secondary": hex_color("#C0C0C0"),
        "accent": hex_color("#808080"),
        "background": bg_hex("#000000"),
    },
}


def resolve_type(thing):
    things_colors = {
        "int": BOLD + BRIGHT_BLUE,
        "float": BOLD + MAGENTA,
        "complex": BRIGHT_MAGENTA + ITALIC,
        "str": BOLD + CYAN,
        "list": BOLD + BRIGHT_GREEN,
        "tuple": UNDERLINE + GREEN,
        "range": GREEN + ITALIC,
        "dict": BOLD + BRIGHT_CYAN,
        "bool": BOLD + YELLOW,
    }

    if thing in things_colors.keys():
        return things_colors[thing] + thing + RESET

    else:
        return RED + thing + RESET