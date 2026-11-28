#!/usr/bin/env python3
"""News image for Friday 27 November 2026.

Draws a one-page newspaper front page, 1024x1024, with pure
standard-library Python. No network, no fonts on disk, no random
numbers, no clock: the same input always writes the same PNG bytes.

Stories, all reported on 27 November 2026:
  1. Kuwait: drone attack kills two Italian technicians; Italy and
     Kuwait blame Iran, Iran denies it.
  2. United States: the US clears SpaceX to launch up to a million
     satellites for orbital data centres.
  3. The Gulf: the US disables a ship breaching the Iran
     blockade, two tankers hit mines in the Strait of Hormuz,
     and a strike hits Saudi Arabia's Jazan refinery, killing
     one worker.
  4. United States: a Thanksgiving storm cuts power to about a
     million people and delays more than 6,000 flights.
  5. New Zealand: the final election count leaves the ruling
     coalition with 65 of 130 seats, one short of a majority,
     and the Opportunity Party holding the balance.
Footer: Mount Mayon, Gaza, Egypt, Zelensky's warning, the EU
summit, Myanmar and chess stories from the same day.
"""

import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (246, 241, 227)
WHITE = (255, 255, 255)
INK = (20, 33, 61)
RED = (193, 39, 45)
TEAL = (0, 120, 113)
GOLD = (212, 160, 23)
BLUE = (36, 90, 166)
ORANGE = (224, 122, 26)
GREEN = (46, 125, 50)
GREY = (96, 96, 96)
DARKGREY = (64, 64, 64)
LIGHTGREY = (210, 205, 190)
YELLOW = (250, 204, 21)

# 5x7 bitmap font. Each glyph is 7 rows of 5 bits, '1' = ink.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
}

# The canvas: one bytearray, 3 bytes per pixel.
PIX = bytearray(W * H * 3)


def set_px(x, y, colour):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        PIX[i] = colour[0]
        PIX[i + 1] = colour[1]
        PIX[i + 2] = colour[2]


def fill(x, y, w, h, colour):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            PIX[i] = colour[0]
            PIX[i + 1] = colour[1]
            PIX[i + 2] = colour[2]


def outline(x, y, w, h, colour, t=2):
    fill(x, y, w, t, colour)
    fill(x, y + h - t, w, t, colour)
    fill(x, y, t, h, colour)
    fill(x + w - t, y, t, h, colour)


def hline(x, y, w, colour, t=2):
    fill(x, y, w, t, colour)


def disc(cx, cy, r, colour):
    for dy in range(-r, r + 1):
        dx = int((r * r - dy * dy) ** 0.5)
        fill(cx - dx, cy + dy, dx * 2 + 1, 1, colour)


def ring(cx, cy, r, colour, t=3):
    for dy in range(-r, r + 1):
        dx = int((r * r - dy * dy) ** 0.5)
        inner = int(max(0, (r - t) * (r - t) - dy * dy) ** 0.5) if abs(dy) < r - t else 0
        fill(cx - dx, cy + dy, dx - inner, 1, colour)
        fill(cx + inner + 1, cy + dy, dx - inner, 1, colour)


def triangle(x1, y1, x2, y2, x3, y3, colour):
    top = min(y1, y2, y3)
    bot = max(y1, y2, y3)
    for yy in range(top, bot + 1):
        xs = []
        for (ax, ay, bx, by) in ((x1, y1, x2, y2), (x2, y2, x3, y3), (x3, y3, x1, y1)):
            if ay == by:
                continue
            if min(ay, by) <= yy <= max(ay, by):
                xs.append(ax + (bx - ax) * (yy - ay) / (by - ay))
        if len(xs) >= 2:
            fill(int(min(xs)), yy, int(max(xs)) - int(min(xs)) + 1, 1, colour)


def text_width(text, scale):
    return len(text) * 6 * scale - scale if text else 0


def draw_text(x, y, text, scale, colour):
    cx = x
    text = text.upper()
    for ch in text:
        glyph = FONT.get(ch, FONT["?"])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == "1":
                    fill(cx + col * scale, y + row * scale, scale, scale, colour)
        cx += 6 * scale
    return cx


def draw_centred(y, text, scale, colour):
    draw_text((W - text_width(text, scale)) // 2, y, text, scale, colour)


def wrap(text, max_w, scale):
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if text_width(trial, scale) <= max_w or not line:
                line = trial
            else:
                lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_wrapped(x, y, text, max_w, scale, colour, leading=None):
    if leading is None:
        leading = 9 * scale
    for line in wrap(text, max_w, scale):
        draw_text(x, y, line, scale, colour)
        y += leading
    return y


# ---- small drawn icons, one per story ----

def icon_drone(x, y):
    # dark drone body, four rotors, red burst underneath
    fill(x + 28, y + 38, 64, 22, INK)
    fill(x + 48, y + 28, 24, 12, INK)
    for rx in (x + 6, x + 96):
        fill(rx, y + 18, 18, 4, DARKGREY)
        fill(rx + 8, y + 8, 2, 12, DARKGREY)
    for rx in (x + 6, x + 96):
        fill(rx, y + 62, 18, 4, DARKGREY)
        fill(rx + 8, y + 60, 2, 12, DARKGREY)
    disc(x + 60, y + 86, 10, RED)
    disc(x + 44, y + 92, 6, ORANGE)
    disc(x + 78, y + 92, 6, ORANGE)
    disc(x + 60, y + 98, 5, GOLD)


def icon_satellite(x, y):
    fill(x + 14, y + 44, 34, 22, BLUE)
    fill(x + 48, y + 38, 52, 34, GOLD)
    fill(x + 100, y + 44, 34, 22, BLUE)
    fill(x + 62, y + 30, 24, 8, INK)
    ring(x + 74, y + 55, 62, TEAL, 3)
    disc(x + 20, y + 18, 4, WHITE)
    disc(x + 128, y + 22, 3, WHITE)


def icon_ship(x, y):
    # a cargo ship on waves, with a burst above it
    fill(x + 58, y + 18, 6, 28, INK)
    fill(x + 64, y + 18, 20, 10, GOLD)
    fill(x + 30, y + 44, 60, 20, RED)
    fill(x + 10, y + 64, 128, 20, INK)
    triangle(x + 138, y + 64, x + 148, y + 64, x + 138, y + 84, INK)
    fill(x + 6, y + 92, 136, 4, BLUE)
    fill(x + 20, y + 100, 110, 4, TEAL)
    disc(x + 118, y + 30, 8, ORANGE)
    disc(x + 130, y + 40, 5, GOLD)


def icon_storm(x, y):
    disc(x + 34, y + 52, 26, INK)
    disc(x + 66, y + 44, 30, INK)
    disc(x + 98, y + 54, 24, INK)
    fill(x + 14, y + 52, 112, 22, INK)
    triangle(x + 62, y + 72, x + 82, y + 72, x + 66, y + 104, YELLOW)
    triangle(x + 82, y + 76, x + 96, y + 76, x + 84, y + 100, YELLOW)
    fill(x + 30, y + 86, 4, 18, BLUE)
    fill(x + 110, y + 86, 4, 18, BLUE)


def thick_line(x1, y1, x2, y2, colour, t=8):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for i in range(steps + 1):
        cx = x1 + (x2 - x1) * i // steps
        cy = y1 + (y2 - y1) * i // steps
        fill(cx - t // 2, cy - t // 2, t, t, colour)


def icon_ballot(x, y):
    fill(x + 26, y + 52, 96, 52, TEAL)
    fill(x + 26, y + 44, 96, 10, INK)
    fill(x + 62, y + 30, 24, 16, WHITE)
    outline(x + 26, y + 44, 96, 60, INK, 3)
    # big green tick above the box
    thick_line(x + 50, y + 28, x + 66, y + 44, GREEN, 9)
    thick_line(x + 66, y + 44, x + 102, y + 8, GREEN, 9)


def panel(x, y, w, h, bar_colour, kicker, title, body, icon=None):
    fill(x, y, w, h, WHITE)
    outline(x, y, w, h, INK, 2)
    fill(x, y, w, 34, bar_colour)
    draw_text(x + 14, y + 10, kicker, 2, WHITE)
    tx = x + 16
    tw = w - 32
    if icon is not None:
        tw = w - 32 - 150
    ty = y + 46
    for line in wrap(title, tw, 3):
        draw_text(tx, ty, line, 3, INK)
        ty += 27
    ty += 4
    draw_wrapped(tx, ty, body, tw, 2, DARKGREY)
    if icon is not None:
        icon(x + w - 148, y + 62)


def main():
    fill(0, 0, W, H, PAPER)

    # Masthead
    fill(0, 0, W, 160, INK)
    draw_text(32, 16, "THE WORLD IN ONE DAY", 3, GOLD)
    draw_text(32, 48, "27 NOVEMBER 2026", 8, WHITE)
    fill(32, 122, 960, 4, GOLD)
    draw_text(32, 134, "FRIDAY  *  FIVE STORIES THAT DEFINED THE DAY", 2, WHITE)

    # Lead story: Kuwait
    panel(24, 176, 976, 218, RED,
          "MIDDLE EAST  -  KUWAIT",
          "DRONE ATTACK KILLS 2 ITALIANS",
          "Italy and Kuwait blame Iran for a drone strike in\n"
          "Kuwait. Two Rheinmetall technicians are dead,\n"
          "two more wounded. Tehran denies any role.",
          icon_drone)

    # Four stories in a 2 x 2 grid
    panel(24, 410, 480, 232, BLUE,
          "SPACE  -  UNITED STATES",
          "1 MILLION\nSATELLITES",
          "SpaceX may launch up to\n"
          "a million satellites for\n"
          "orbital data centres.\n"
          "FCC clears Starmind plan.",
          icon_satellite)
    panel(520, 410, 480, 232, ORANGE,
          "GULF  -  ENERGY AND SHIPPING",
          "GULF SHIPS HIT\nAS BLOCKADE BITES",
          "US disables a ship\n"
          "in the Iran blockade.\n"
          "Two tankers hit mines.\n"
          "Saudi refinery hit,\n"
          "1 worker killed.",
          icon_ship)
    panel(24, 658, 480, 232, TEAL,
          "WEATHER  -  UNITED STATES",
          "THANKSGIVING\nSTORM CUTS POWER",
          "Nearly 1 million lose\n"
          "power. Over 6,000\n"
          "flights delayed by\n"
          "the storms.",
          icon_storm)
    panel(520, 658, 480, 232, GREEN,
          "POLITICS  -  NEW ZEALAND",
          "NZ COALITION ONE\nSEAT SHORT",
          "65 of 130 seats, one\n"
          "short. Opportunity\n"
          "Party holds the\n"
          "balance. Talks begin.",
          icon_ballot)

    # Footer: also today, lines laid out in sequence so none overlap
    fill(24, 906, 976, 94, INK)
    draw_text(40, 916, "ALSO TODAY", 2, GOLD)
    fy = draw_wrapped(40, 938,
                      "MAYON ERUPTS, ASH 3,000 M  *  "
                      "GAZA - ISRAEL KILLS 10  *  "
                      "EGYPT - TANKER FIRE KILLS 31  *  "
                      "ZELENSKY WARNS OF MAJOR RUSSIAN STRIKE  *  "
                      "EU SUMMIT ENDS WITH NO UKRAINE DEAL  *  "
                      "MYANMAR REJECTS ICJ RULING  *  "
                      "CHESS - GUKESH AND SINDAROV DRAW GAME 3",
                      944, 2, WHITE)

    write_png()


def chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png():
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw.extend(PIX[yy * W * 3:(yy + 1) * W * 3])
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png)


if __name__ == "__main__":
    main()
