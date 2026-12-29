"""Builds the two banners of the profile README.

What it draws
-------------
A printed circuit board: one chip ("one codebase") is connected to six devices,
one for each platform supported by Flutter.

  assets/banner-wide.svg    -> computers and tablets
  assets/banner-narrow.svg  -> phones (the README picks it by screen width)

How to run it
-------------
  pip install Hershey-Fonts
  python tool/build_banner.py

How to change it
----------------
- Name or role:   PERSON_NAME and PERSON_ROLE below.
- Colors:         the constants that end with _COLOR.
- Devices:        DEVICES, a list of (label, function that draws it).

Every text is drawn as lines, so the banner looks the same on every computer:
an SVG shown inside a README cannot load fonts.
"""

from pathlib import Path

from HersheyFonts import HersheyFonts

PERSON_NAME = ("Andrea", "Condorelli")
PERSON_ROLE = "Flutter developer in Milan"
CHIP_LABEL = ("one", "codebase")
ALTERNATIVE_TEXT = (
    "Andrea Condorelli, Flutter developer in Milan. A circuit board where one chip, "
    "labelled one codebase, is connected to Android, iOS, web, Windows, macOS and Linux."
)

BOARD_COLOR = "#123f7a"  # Solder mask, the blue paint of the board.
TRACE_COLOR = "#3d7cc0"  # Copper covered by the paint.
GOLD_COLOR = "#e8bd55"  # Copper not covered: pads, holes, signals.
PRINT_COLOR = "#f3f6fa"  # White ink used for drawings and texts.
SCREEN_COLOR = "#0c2d59"  # Device screens.
CHIP_COLOR = "#17191d"
CHIP_TEXT_COLOR = "#d3d8df"

DEVICE_WIDTH = 170
DEVICE_HEIGHT = 112
CHIP_SIZE = 170
DISTANCE_BETWEEN_TRACES = 20

# Seconds between one signal and the next one.
ANIMATION_SECONDS = 6

OUTPUT_FOLDER = Path(__file__).resolve().parent.parent / "assets"

line_font = HersheyFonts()
line_font.load_default_font("futural")


# ---------------------------------------------------------------- small helpers


def rectangle(x, y, width, height, radius=0, style=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="{radius:g}" {style}/>'


def line_text(text, x, y, height, thickness, color=PRINT_COLOR, centered=False):
    """Draws [text] with lines. [x] and [y] are the start of the baseline, [height] is that of a capital letter."""
    scale = height / 21  # Capital letters of this font are 21 units tall.
    strokes = [list(stroke) for stroke in line_font.strokes_for_text(text)]
    all_x = [point[0] for stroke in strokes for point in stroke]
    all_y = [point[1] for stroke in line_font.strokes_for_text("H") for point in stroke]
    baseline = max(all_y)
    left, width = min(all_x), (max(all_x) - min(all_x)) * scale
    start_x = x - width / 2 if centered else x
    path = "".join(
        "M" + "L".join(f"{start_x + (px - left) * scale:.1f} {y + (py - baseline) * scale:.1f}" for px, py in stroke)
        for stroke in strokes
    )
    return (
        f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{thickness}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


# -------------------------------------------------------------------- devices
# Every function draws inside a box of DEVICE_WIDTH x DEVICE_HEIGHT.
# The class "screen" marks the part that lights up when the signal arrives.


def draw_android():
    """An open foldable phone, with the fold in the middle."""
    return (
        rectangle(31, 4, 108, 104, 10, 'class="screen"')
        + '<path d="M85 4V108" stroke-dasharray="5 6"/><circle cx="112" cy="15" r="2.5"/>'
    )


def draw_ios():
    return rectangle(58, 2, 54, 108, 12, 'class="screen"') + rectangle(76, 11, 18, 4, 2)


def draw_web():
    """A browser: tab bar and address bar."""
    return (
        rectangle(8, 6, 154, 100, 8, 'class="screen"')
        + '<path d="M8 32H162"/>'
        + rectangle(50, 14, 98, 10, 5)
        + '<path d="M26 14L20 19L26 24M38 14V24"/>'
    )


def draw_windows():
    """A monitor with a window: its buttons are on the right."""
    return (
        rectangle(8, 4, 154, 84, 5, 'class="screen"')
        + '<path d="M85 88V106M58 106H112"/>'
        + rectangle(36, 20, 98, 52, 3)
        + '<path d="M36 34H134M100 27H106M112 24H118V30H112ZM124 24L130 30M130 24L124 30" stroke-width="2"/>'
    )


def draw_macos():
    """A laptop with a window: its buttons are on the left."""
    return (
        rectangle(24, 4, 122, 82, 7, 'class="screen"')
        + '<path d="M4 98H166C166 104 162 106 158 106H12C8 106 4 104 4 98Z"/>'
        + rectangle(44, 20, 82, 50, 6)
        + '<g stroke-width="2"><circle cx="53" cy="28" r="2.5"/><circle cx="62" cy="28" r="2.5"/>'
        + '<circle cx="71" cy="28" r="2.5"/></g>'
    )


def draw_linux():
    """A monitor with a terminal."""
    return (
        rectangle(8, 4, 154, 84, 5, 'class="screen"')
        + '<path d="M85 88V106M58 106H112M30 26L44 38L30 50M52 52H72"/>'
    )


DEVICES = [
    ("Android", draw_android),
    ("iOS", draw_ios),
    ("Web", draw_web),
    ("Windows", draw_windows),
    ("macOS", draw_macos),
    ("Linux", draw_linux),
]


def place_device(draw_function, x, y):
    return (
        f'<g transform="translate({x:g} {y:g})" fill="none" stroke="{PRINT_COLOR}" stroke-width="3" '
        f'stroke-linejoin="round" stroke-linecap="round">{draw_function()}</g>'
    )


# -------------------------------------------------------------- board and chip


def draw_board(width, height):
    """The board has four real holes: the page behind it is visible through them."""
    corner, hole, margin = 26, 11, 38
    outline = (
        f"M{corner} 0H{width - corner}A{corner} {corner} 0 0 1 {width} {corner}V{height - corner}"
        f"A{corner} {corner} 0 0 1 {width - corner} {height}H{corner}A{corner} {corner} 0 0 1 0 {height - corner}"
        f"V{corner}A{corner} {corner} 0 0 1 {corner} 0Z"
    )
    centers = [(x, y) for x in (margin, width - margin) for y in (margin, height - margin)]
    holes = "".join(f"M{x - hole} {y}a{hole} {hole} 0 1 0 {hole * 2} 0a{hole} {hole} 0 1 0 -{hole * 2} 0Z" for x, y in centers)
    rings = "".join(
        f'<circle cx="{x}" cy="{y}" r="{hole + 3}" fill="none" stroke="{GOLD_COLOR}" stroke-width="6"/>' for x, y in centers
    )
    return f'<path fill="{BOARD_COLOR}" fill-rule="evenodd" d="{outline}{holes}"/>{rings}'


def draw_chip(center_x, center_y):
    """The chip, with six pins on each side."""
    half = CHIP_SIZE / 2
    pins = ""
    for index in range(6):
        offset = (index - 2.5) * DISTANCE_BETWEEN_TRACES
        for side in (-1, 1):
            edge = side * (half + 7)
            pins += rectangle(center_x + edge - 9, center_y + offset - 5, 18, 10, 2)
            pins += rectangle(center_x + offset - 5, center_y + edge - 9, 10, 18, 2)
    first_line, second_line = CHIP_LABEL
    return (
        f'<g fill="{GOLD_COLOR}">{pins}</g>'
        + rectangle(center_x - half, center_y - half, CHIP_SIZE, CHIP_SIZE, 6, f'fill="{CHIP_COLOR}"')
        + f'<circle cx="{center_x - half + 18}" cy="{center_y - half + 18}" r="5" fill="none" stroke="{CHIP_TEXT_COLOR}" stroke-width="2"/>'
        + line_text(first_line, center_x, center_y - 6, 19, 2.6, CHIP_TEXT_COLOR, centered=True)
        + line_text(second_line, center_x, center_y + 27, 19, 2.6, CHIP_TEXT_COLOR, centered=True)
    )


def draw_traces(trace_paths, pad_positions):
    """The connections: the copper, the signal that runs on it, and the gold pad at the end."""
    copper = "".join(f'<path d="{path}"/>' for path in trace_paths)
    signals = "".join(f'<path class="signal" pathLength="100" d="{path}"/>' for path in trace_paths)
    pads = "".join(f'<circle cx="{x:g}" cy="{y:g}" r="7" fill="{GOLD_COLOR}"/><circle cx="{x:g}" cy="{y:g}" r="2.6" fill="{BOARD_COLOR}"/>' for x, y in pad_positions)
    return (
        f'<g fill="none" stroke="{TRACE_COLOR}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">{copper}</g>'
        f'<g fill="none" stroke="{GOLD_COLOR}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">{signals}</g>{pads}'
    )


# The signal leaves the chip, then the six screens light up together.
# Without the animation, or for people who asked for less motion, the drawing is still complete.
STYLE = f"""<style>
.screen{{fill:{SCREEN_COLOR}}}
.signal{{stroke-dasharray:7 200;stroke-dashoffset:8;opacity:0}}
@media (prefers-reduced-motion:no-preference){{
.signal{{animation:run {ANIMATION_SECONDS}s linear infinite}}
.screen{{animation:light {ANIMATION_SECONDS}s linear infinite}}
}}
@keyframes run{{0%,8%{{stroke-dashoffset:7;opacity:0}}9%{{opacity:1}}37%{{opacity:1}}38%,100%{{stroke-dashoffset:-100;opacity:0}}}}
@keyframes light{{0%,36%{{fill:{SCREEN_COLOR}}}40%,58%{{fill:#2f6fb8}}85%,100%{{fill:{SCREEN_COLOR}}}}}
</style>"""


def write_svg(file_name, width, height, content):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">'
        f"<title>{ALTERNATIVE_TEXT}</title>{STYLE}{draw_board(width, height)}{content}</svg>\n"
    )
    (OUTPUT_FOLDER / file_name).write_text(svg, encoding="utf-8")


# -------------------------------------------------------------------- layouts


def build_wide_banner():
    """The signals run to the right. Three devices are above them and three below."""
    width, height = 1200, 650
    chip_x, chip_y = 180, 394
    column_centers = (604, 822, 1040)
    row_above, row_below = 188, 488

    traces, pads, devices = [], [], []
    for index, (label, draw_function) in enumerate(DEVICES):
        is_above, column = index < 3, index % 3
        center_x = column_centers[column]
        # The outer traces turn first, so they never cross.
        order_from_center = 2 - column
        lane = (order_from_center + 0.5) * DISTANCE_BETWEEN_TRACES * (-1 if is_above else 1)
        lane_y = chip_y + lane
        pad_y = row_above + DEVICE_HEIGHT + 14 if is_above else row_below - 14
        bend = 18 if is_above else -18
        traces.append(f"M{chip_x + CHIP_SIZE / 2 + 14:g} {lane_y:g}H{center_x - 18}L{center_x} {lane_y - bend:g}V{pad_y}")
        pads.append((center_x, pad_y))
        device_y = row_above if is_above else row_below
        devices.append(place_device(draw_function, center_x - DEVICE_WIDTH / 2, device_y))
        label_y = row_above - 14 if is_above else row_below + DEVICE_HEIGHT + 30
        devices.append(line_text(label, center_x, label_y, 19, 2.6, centered=True))
    content = (
        line_text(" ".join(PERSON_NAME), 92, 118, 70, 9)
        + line_text(PERSON_ROLE, 95, 222, 20, 2.7)
        + draw_traces(traces, pads)
        + "".join(devices)
        + draw_chip(chip_x, chip_y)
    )
    write_svg("banner-wide.svg", width, height, content)


def build_narrow_banner():
    """The signals run down. Three devices are on the left and three on the right."""
    width, height = 640, 1000
    chip_x, chip_y = 320, 402
    row_centers = (612, 768, 924)

    traces, pads, devices = [], [], []
    for index, (label, draw_function) in enumerate(DEVICES):
        is_left, row = index < 3, index % 3
        center_y = row_centers[row]
        order_from_center = 2 - row
        side = -1 if is_left else 1
        lane_x = chip_x + side * (order_from_center + 0.5) * DISTANCE_BETWEEN_TRACES
        device_x = 56 if is_left else width - 56 - DEVICE_WIDTH
        pad_x = chip_x + side * 74
        traces.append(f"M{lane_x:g} {chip_y + CHIP_SIZE / 2 + 14:g}V{center_y - 14}L{lane_x + side * 14:g} {center_y}H{pad_x}")
        pads.append((pad_x, center_y))
        devices.append(place_device(draw_function, device_x, center_y - DEVICE_HEIGHT / 2))
        devices.append(line_text(label, device_x + DEVICE_WIDTH / 2, center_y - DEVICE_HEIGHT / 2 - 14, 22, 3, centered=True))
    content = (
        line_text(PERSON_NAME[0], 76, 124, 62, 9)
        + line_text(PERSON_NAME[1], 76, 212, 62, 9)
        + line_text(PERSON_ROLE, 78, 270, 25, 3.2)
        + draw_traces(traces, pads)
        + "".join(devices)
        + draw_chip(chip_x, chip_y)
    )
    write_svg("banner-narrow.svg", width, height, content)


if __name__ == "__main__":
    OUTPUT_FOLDER.mkdir(exist_ok=True)
    build_wide_banner()
    build_narrow_banner()
