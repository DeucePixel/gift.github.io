# ...existing code...
import turtle

# --- configuration (video removed) ---
MESSAGE = "AIDS"          # text to draw (literal zeros)
DESIRED_MAX_SCALE = 6
GAP_FACTOR = 0.55

# --- screen setup (no spiral) ---
s = turtle.Screen()
s.bgcolor("black")
s.setup(width=0.95, height=0.85)
s.tracer(0, 0)  # batch updates

# --- text turtle setup ---
text_t = turtle.Turtle()
text_t.hideturtle()
text_t.penup()
text_t.color("orange")
text_t.speed(0)

# 7x5 base patterns using '0' and spaces
BASE = {
    "A": [" 000 ", "0   0", "0   0", "00000", "0   0", "0   0", "0   0"],
    "I": ["00000", "  0  ", "  0  ", "  0  ", "  0  ", "  0  ", "00000"],
    "D": ["0000 ", "0   0", "0   0", "0   0", "0   0", "0   0", "0000 "],
    "S": [" 000 ", "0   0", "0    ", " 000 ", "    0", "0   0", " 000 "],
    " ": ["     "] * 7,
}

# --- determine best scale and font so the entire word fits ---
base_cols = 5
base_rows = 7

win_w = s.window_width()
win_h = s.window_height()
max_width = win_w * 0.92
max_height = win_h * 0.52  # leave vertical room

best = None
for scale in range(DESIRED_MAX_SCALE, 0, -1):
    max_font = max(6, int(max_height / (base_rows * scale) * 0.9))
    max_font = min(max_font, 40)
    for font_size in range(max_font, 5, -1):
        char_w = font_size * 0.6
        letter_w = base_cols * scale * char_w
        gap = letter_w * GAP_FACTOR
        n = len(MESSAGE)
        total_w = n * letter_w + (n - 1) * gap
        total_h = base_rows * scale * (font_size * 1.02)
        if total_w <= max_width and total_h <= max_height:
            best = (scale, font_size, letter_w, gap)
            break
    if best:
        break

if not best:
    scale, font_size = 1, 8
    char_w = font_size * 0.6
    letter_w = base_cols * scale * char_w
    gap = letter_w * GAP_FACTOR
else:
    scale, font_size, letter_w, gap = best
char_w = font_size * 0.6
rows = base_rows * scale

# --- build scaled letter blocks (list of strings per letter) ---
def build_scaled(letter):
    base = BASE.get(letter, BASE[" "])
    scaled = []
    for row in base:
        expanded = "".join(("0" * scale) if ch == "0" else (" " * scale) for ch in row)
        for _ in range(scale):
            scaled.append(expanded)
    return scaled

sequence = [build_scaled(ch) for ch in MESSAGE]

# --- compute layout positions ---
total_width = len(sequence) * letter_w + (len(sequence) - 1) * gap
start_x = - total_width / 2
start_y = int(win_h * 0.16)  # slightly above center

def draw_message(visible=True):
    text_t.clear()
    if not visible:
        return
    for r in range(rows):
        x = start_x
        y = start_y + (rows / 2 - r) * (font_size * 1.02)
        for letter in sequence:
            line = letter[r]
            text_t.goto(x, y)
            text_t.write(line, font=("Courier", font_size, "bold"))
            x += letter_w + gap

# --- flashing forever (non-blocking using ontimer) ---
ON_MS = 450
OFF_MS = 350
visible = True

draw_message(True)
s.update()

def toggle():
    global visible
    visible = not visible
    draw_message(visible)
    s.update()
    turtle.ontimer(toggle, ON_MS if visible else OFF_MS)

turtle.ontimer(toggle, ON_MS)

turtle.done()
# ...existing code...