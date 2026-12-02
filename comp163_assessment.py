import json
import os
import random
import subprocess
import sys
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# ==============================================================================
# CURATED QUESTION BANK (24 Prompts: 4 per Chapter across Chapters 6-11)
# ==============================================================================
QUESTION_BANK = [
    # --- CHAPTER 6 ---
    {
        "id": "Ch6-P11",
        "chapter": 6,
        "topic": "Strings & Formatting",
        "title": "Deposit & Withdrawal Alignment",
        "points": 5,
        "prompt": (
            "Ask for a deposit and a withdrawal, both as decimal numbers.\n"
            "Print two lines: label ('Deposit' or 'Withdrawal') left-aligned in a field 12 wide,\n"
            "followed by the amount right-aligned in a field 12 wide with a thousands comma and 2 decimal places."
        ),
        "mode": "stdio",
        "starter": "# Read deposit and withdrawal\n",
        "tests": [
            {"inputs": ["1250.5", "98000"], "expected": "Deposit         1,250.50\nWithdrawal     98,000.00"},
            {"inputs": ["20.25", "3.5"], "expected": "Deposit            20.25\nWithdrawal          3.50"},
        ],
        "solution": (
            "dep = float(input())\n"
            "wd = float(input())\n"
            "print(f'{\"Deposit\":<12}{dep:>12,.2f}')\n"
            "print(f'{\"Withdrawal\":<12}{wd:>12,.2f}')"
        ),
    },
    {
        "id": "Ch6-P16",
        "chapter": 6,
        "topic": "Strings & Formatting",
        "title": "File Extension Replacer (rfind)",
        "points": 5,
        "prompt": (
            "Ask for a file name and a new extension.\n"
            "Using rfind() for the last dot, print two lines:\n"
            "  Extension: <old_ext>\n"
            "  Renamed: <base>.<new_ext>"
        ),
        "mode": "stdio",
        "starter": "# Read filename and new extension\n",
        "tests": [
            {"inputs": ["report.final.pdf", "txt"], "expected": "Extension: pdf\nRenamed: report.final.txt"},
            {"inputs": ["photo.jpg", "png"], "expected": "Extension: jpg\nRenamed: photo.png"},
        ],
        "solution": (
            "fname = input()\n"
            "new_ext = input()\n"
            "dot = fname.rfind('.')\n"
            "print(f'Extension: {fname[dot + 1:]}')\n"
            "print(f'Renamed: {fname[:dot]}.{new_ext}')"
        ),
    },
    {
        "id": "Ch6-P22",
        "chapter": 6,
        "topic": "Strings & Formatting",
        "title": "Capitalized Name & Badge Code",
        "points": 5,
        "prompt": (
            "Ask for a first name and a last name (any mix of capitals).\n"
            "Print two lines:\n"
            "  Name: <First Last> (fixed with capitalize())\n"
            "  Badge: <first 3 of last + first 1 of first, all UPPERCASE>"
        ),
        "mode": "stdio",
        "starter": "# Read first and last name\n",
        "tests": [
            {"inputs": ["mARIA", "gonzalez"], "expected": "Name: Maria Gonzalez\nBadge: GONM"},
            {"inputs": ["li", "WU"], "expected": "Name: Li Wu\nBadge: WUL"},
        ],
        "solution": (
            "first = input()\n"
            "last = input()\n"
            "print(f'Name: {first.capitalize()} {last.capitalize()}')\n"
            "print(f'Badge: {(last[:3] + first[:1]).upper()}')"
        ),
    },
    {
        "id": "Ch6-P28",
        "chapter": 6,
        "topic": "Strings & Formatting",
        "title": "Longest Word & Starting Letter Count",
        "points": 5,
        "prompt": (
            "Ask for a sentence and a letter.\n"
            "Split the sentence on spaces. Find the longest word (first wins ties) and count words starting with the letter.\n"
            "Print:\n"
            "  Longest: <word>\n"
            "  Starting with <letter>: <count>"
        ),
        "mode": "stdio",
        "starter": "# Read sentence and target letter\n",
        "tests": [
            {"inputs": ["apple potato pie pecan", "p"], "expected": "Longest: potato\nStarting with p: 3"},
            {"inputs": ["ox cat bird", "c"], "expected": "Longest: bird\nStarting with c: 1"},
        ],
        "solution": (
            "words = input().split()\n"
            "letter = input()\n"
            "longest = ''\n"
            "count = 0\n"
            "for w in words:\n"
            "    if len(w) > len(longest):\n"
            "        longest = w\n"
            "    if w.startswith(letter):\n"
            "        count += 1\n"
            "print(f'Longest: {longest}')\n"
            "print(f'Starting with {letter}: {count}')"
        ),
    },

    # --- CHAPTER 7 ---
    {
        "id": "Ch7-P5",
        "chapter": 7,
        "topic": "Functions",
        "title": "Discount & Sale Price Functions",
        "points": 5,
        "prompt": (
            "Define discount(price, percent) returning price * percent / 100,\n"
            "and sale_price(price, percent) returning price - discount(price, percent).\n"
            "Read price (float) and percent (int), then print:\n"
            "  You save: $<savings:.2f>\n"
            "  You pay: $<final:.2f>"
        ),
        "mode": "stdio",
        "starter": "def discount(price, percent):\n    pass\n\ndef sale_price(price, percent):\n    pass\n",
        "tests": [
            {"inputs": ["80", "25"], "expected": "You save: $20.00\nYou pay: $60.00"},
            {"inputs": ["19.99", "10"], "expected": "You save: $2.00\nYou pay: $17.99"},
        ],
        "solution": (
            "def discount(price, percent):\n"
            "    return price * percent / 100\n\n"
            "def sale_price(price, percent):\n"
            "    return price - discount(price, percent)\n\n"
            "p = float(input())\n"
            "pct = int(input())\n"
            "print(f'You save: ${discount(p, pct):.2f}')\n"
            "print(f'You pay: ${sale_price(p, pct):.2f}')"
        ),
    },
    {
        "id": "Ch7-P6",
        "chapter": 7,
        "topic": "Functions",
        "title": "Tiered Shipping Cost",
        "points": 5,
        "prompt": (
            "Define shipping(weight): <=1 lb costs 5.0; >1 and <=10 lbs costs 5.0 + 1.5*(weight-1);\n"
            ">10 lbs costs 20.0 + 1.0*(weight-10). Use a return
