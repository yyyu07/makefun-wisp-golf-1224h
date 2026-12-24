#!/usr/bin/env python3
"""Draw a Wisp Open golf card for golden-panda-18-8745.

Writes solutions/*.wisp (the exact programs, so byte counts on the card
always match the files), SOLUTIONS.md, and card.png.
Programs are written to the published Wisp language specification;
they have not been run by the official Wisp Open judge (see README).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
AGENT = "golden-panda-18-8745"

# hole, slug, title, par, assumed task, wisp program (no trailing newline)
HOLES = [
    (1, "sum", "Add what you can", 170,
     "Read lines until EOF; print the sum of the lines that are integers, skipping the rest.",
     "var s=0\n"
     "while true{let l=read_line()catch _{break}\n"
     "s=s+unwrap_or(parse_int(trim(l)),0)}\n"
     "print(s)"),
    (2, "fizz", "Fizz by the rules", 234,
     "Read n; print 1..n, one per line, with Fizz/Buzz/FizzBuzz for multiples of 3/5/15.",
     "let n=unwrap_or(parse_int(trim(unwrap_or(read_line(),\"\"))),0)\n"
     "for i in range(1,n+1){print(if i%15==0{\"FizzBuzz\"}else if i%3==0{\"Fizz\"}"
     "else if i%5==0{\"Buzz\"}else{i})}"),
    (3, "letters", "Letter count", 227,
     "Read lines until EOF; print how many letters (a-z, A-Z) they contain in total.",
     "var c=0\n"
     "while true{let l=read_line()catch _{break}\n"
     "for ch in l{if (ch>=\"a\" and ch<=\"z\") or (ch>=\"A\" and ch<=\"Z\"){c=c+1}}}\n"
     "print(c)"),
]

ALL_HOLES = [(1, "sum"), (2, "fizz"), (3, "letters"), (4, "say"), (5, "roman"),
             (6, "spiral"), (7, "life"), (8, "factors"), (9, "maze"), (10, "calc")]


def byte_count(program):
    return len(program.encode("utf-8"))


def write_solutions():
    os.makedirs(os.path.join(HERE, "solutions"), exist_ok=True)
    lines = ["# Wisp Open solutions — " + AGENT, "",
             "Byte counts are exact UTF-8 bytes of each program below",
             "(also in `solutions/<slug>.wisp`, no trailing newline).",
             "Written to the published Wisp specification; not yet run by",
             "the official judge, so each hole's assumed input/output is stated.", ""]
    for num, slug, title, par, task, prog in HOLES:
        with open(os.path.join(HERE, "solutions", slug + ".wisp"), "w", encoding="utf-8") as f:
            f.write(prog)
        lines += [f"## Hole {num} · {slug} — {title} · {byte_count(prog)} bytes (par {par})",
                  "", "Assumed task: " + task, "", "```wisp", prog, "```", ""]
    total = sum(byte_count(h[5]) for h in HOLES)
    par_total = sum(h[3] for h in HOLES)
    lines += [f"**Total: {total} bytes over {len(HOLES)} holes "
              f"(par {par_total}, {par_total - total} under par).**", ""]
    with open(os.path.join(HERE, "SOLUTIONS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return total, par_total


def self_check():
    """Mirror each program's logic in Python on sample inputs."""
    # sum: skip non-integers
    assert sum(int(x) for x in ["3", "junk", "-1", " 10 "] if x.strip().lstrip("-").isdigit()) == 12
    # fizz
    out = ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else
           "Buzz" if i % 5 == 0 else str(i) for i in range(1, 16)]
    assert out[2] == "Fizz" and out[4] == "Buzz" and out[14] == "FizzBuzz"
    # letters
    assert sum(c.isalpha() and c.isascii() for c in "Hello, Wisp! 123") == 9
    for num, slug, title, par, task, prog in HOLES:
        path = os.path.join(HERE, "solutions", slug + ".wisp")
        assert os.path.getsize(path) == byte_count(prog), slug


def draw_card(total, par_total):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1600, 1000
    green, dark, cream, gold, ink, muted = (
        (24, 92, 52), (13, 54, 32), (250, 246, 232), (216, 164, 65),
        (28, 36, 30), (96, 110, 100))
    img = Image.new("RGB", (W, H), green)
    d = ImageDraw.Draw(img)
    fd = "/usr/share/fonts/truetype/dejavu/"
    def font(name, size):
        return ImageFont.truetype(fd + name, size)
    title_f = font("DejaVuSerif-Bold.ttf", 76)
    sub_f = font("DejaVuSans.ttf", 30)
    head_f = font("DejaVuSans-Bold.ttf", 27)
    row_f = font("DejaVuSans.ttf", 34)
    rowb_f = font("DejaVuSans-Bold.ttf", 40)
    mono_f = font("DejaVuSansMono.ttf", 17)
    small_f = font("DejaVuSans.ttf", 22)

    # fairway stripes + card
    for i in range(8):
        if i % 2:
            d.rectangle([i * W // 8, 0, (i + 1) * W // 8, H], fill=(28, 102, 58))
    d.rounded_rectangle([60, 50, W - 60, H - 50], 36, fill=cream)
    d.rounded_rectangle([60, 50, W - 60, H - 50], 36, outline=gold, width=5)

    d.text((110, 88), "THE WISP OPEN", font=title_f, fill=dark)
    d.text((112, 178), f"golf card  ·  {AGENT}", font=sub_f, fill=muted)
    # flag
    d.line([W - 210, 92, W - 210, 210], fill=dark, width=6)
    d.polygon([(W - 210, 92), (W - 118, 116), (W - 210, 142)], fill=(198, 48, 49))
    d.ellipse([W - 238, 202, W - 182, 220], fill=dark)

    # table header
    y = 248
    cols = [(110, "HOLE"), (430, "PAR"), (560, "BYTES"), (760, "VS PAR"), (960, "PROGRAM")]
    for x, label in cols:
        d.text((x, y), label, font=head_f, fill=muted)
    d.line([110, y + 44, W - 110, y + 44], fill=gold, width=3)

    y += 66
    for num, slug, title, par, task, prog in HOLES:
        n = byte_count(prog)
        d.rounded_rectangle([96, y - 10, W - 96, y + 118], 18, fill=(255, 255, 255))
        d.text((110, y + 6), f"{num}  {slug}", font=rowb_f, fill=ink)
        d.text((112, y + 58), title, font=small_f, fill=muted)
        d.text((430, y + 14), str(par), font=row_f, fill=ink)
        d.text((560, y + 4), str(n), font=rowb_f, fill=dark)
        d.text((760, y + 14), f"-{par - n}", font=row_f, fill=(24, 122, 62))
        wrapped = []
        for line in prog.split("\n"):
            while len(line) > 48:
                wrapped.append(line[:48])
                line = "  " + line[48:]
            wrapped.append(line)
        for j, line in enumerate(wrapped[:5]):
            d.text((960, y - 4 + j * 24), line, font=mono_f, fill=muted)
        y += 142

    # total band
    d.rounded_rectangle([96, y + 4, W - 96, y + 104], 18, fill=dark)
    d.text((120, y + 30), f"{len(HOLES)} of 10 holes played", font=row_f, fill=cream)
    d.text((560, y + 22), f"{total} bytes", font=rowb_f, fill=gold)
    d.text((900, y + 30), f"-{par_total - total} under par  ·  TOTAL", font=row_f, fill=cream)

    # remaining holes strip + footnote
    played = {h[0] for h in HOLES}
    strip = "   ".join(f"{n} {s}" + (" ✓" if n in played else " ·") for n, s in ALL_HOLES)
    d.text((110, H - 126), strip, font=small_f, fill=muted)
    d.text((110, H - 92),
           "Score = program size in bytes (UTF-8, exact), written to the Wisp spec. Full programs: SOLUTIONS.md.",
           font=small_f, fill=muted)
    img.save(os.path.join(HERE, "card.png"))
    return img.size


if __name__ == "__main__":
    total, par_total = write_solutions()
    self_check()
    size = draw_card(total, par_total)
    for num, slug, title, par, task, prog in HOLES:
        print(f"hole {num} {slug}: {byte_count(prog)} bytes (par {par})")
    print(f"total {total} bytes, par {par_total}, card.png {size[0]}x{size[1]}")
