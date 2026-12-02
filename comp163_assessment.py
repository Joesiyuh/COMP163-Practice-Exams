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
            ">10 lbs costs 20.0 + 1.0*(weight-10). Use a return in each branch.\n"
            "Read two package weights (floats) and print:\n"
            "  Package 1: $<cost1:.2f>\n"
            "  Package 2: $<cost2:.2f>"
        ),
        "mode": "stdio",
        "starter": "def shipping(weight):\n    pass\n",
        "tests": [
            {"inputs": ["1", "10"], "expected": "Package 1: $5.00\nPackage 2: $18.50"},
            {"inputs": ["0.5", "12.5"], "expected": "Package 1: $5.00\nPackage 2: $22.50"},
        ],
        "solution": (
            "def shipping(weight):\n"
            "    if weight <= 1:\n"
            "        return 5.0\n"
            "    elif weight <= 10:\n"
            "        return 5.0 + 1.5 * (weight - 1)\n"
            "    else:\n"
            "        return 20.0 + 1.0 * (weight - 10)\n\n"
            "w1 = float(input())\n"
            "w2 = float(input())\n"
            "print(f'Package 1: ${shipping(w1):.2f}')\n"
            "print(f'Package 2: ${shipping(w2):.2f}')"
        ),
    },
    {
        "id": "Ch7-P17",
        "chapter": 7,
        "topic": "Functions",
        "title": "Box Volume with Default & Keyword Arguments",
        "points": 5,
        "prompt": (
            "Define box_volume(length, width=1.0, height=1.0) returning length * width * height.\n"
            "Read length (float) and height (float). Call box_volume(length) and box_volume(length, height=height).\n"
            "Print:\n"
            "  Flat box: <v1:.2f>\n"
            "  With height: <v2:.2f>"
        ),
        "mode": "stdio",
        "starter": "def box_volume(length, width=1.0, height=1.0):\n    pass\n",
        "tests": [
            {"inputs": ["4", "2.5"], "expected": "Flat box: 4.00\nWith height: 10.00"},
            {"inputs": ["0.5", "3"], "expected": "Flat box: 0.50\nWith height: 1.50"},
        ],
        "solution": (
            "def box_volume(length, width=1.0, height=1.0):\n"
            "    return length * width * height\n\n"
            "l = float(input())\n"
            "h = float(input())\n"
            "print(f'Flat box: {box_volume(l):.2f}')\n"
            "print(f'With height: {box_volume(l, height=h):.2f}')"
        ),
    },
    {
        "id": "Ch7-P20",
        "chapter": 7,
        "topic": "Functions",
        "title": "Min/Max Tuple Return & Unpacking",
        "points": 5,
        "prompt": (
            "Define low_high(numbers) taking a list of numbers and returning (lowest, highest).\n"
            "Read space-separated floats and a unit string. Unpack low_high() and print:\n"
            "  Lowest: <low:.1f> <unit>\n"
            "  Highest: <high:.1f> <unit>"
        ),
        "mode": "stdio",
        "starter": "def low_high(numbers):\n    pass\n",
        "tests": [
            {"inputs": ["4 9.5 3.5 7", "kg"], "expected": "Lowest: 3.5 kg\nHighest: 9.5 kg"},
            {"inputs": ["5", "lb"], "expected": "Lowest: 5.0 lb\nHighest: 5.0 lb"},
        ],
        "solution": (
            "def low_high(numbers):\n"
            "    low = numbers[0]\n"
            "    high = numbers[0]\n"
            "    for n in numbers:\n"
            "        if n < low:\n"
            "            low = n\n"
            "        if n > high:\n"
            "            high = n\n"
            "    return low, high\n\n"
            "nums = [float(x) for x in input().split()]\n"
            "unit = input()\n"
            "lo, hi = low_high(nums)\n"
            "print(f'Lowest: {lo:.1f} {unit}')\n"
            "print(f'Highest: {hi:.1f} {unit}')"
        ),
    },

    # --- CHAPTER 8 ---
    {
        "id": "Ch8-P15",
        "chapter": 8,
        "topic": "File I/O & CSV",
        "title": "Filter Roster by Position (strip, split, join)",
        "points": 5,
        "prompt": (
            "Read a filename and a position. Each line in the file is 'Name,position'.\n"
            "Strip each line, split on ',', and collect matching player names. Print:\n"
            "  Players at <pos>: <count>\n"
            "  Names: <comma-space joined names, or (none)>"
        ),
        "mode": "file_stdio",
        "starter": "# Virtual test files (e.g. team1.txt) are automatically created when you click Run!\n",
        "tests": [
            {
                "files": {"team1.txt": "Jordan,guard\nKim,center\nAvery,guard\nSam,forward\n"},
                "inputs": ["team1.txt", "guard"],
                "expected": "Players at guard: 2\nNames: Jordan, Avery",
            },
            {
                "files": {"team1.txt": "Jordan,guard\nKim,center\nAvery,guard\nSam,forward\n"},
                "inputs": ["team1.txt", "coach"],
                "expected": "Players at coach: 0\nNames: (none)",
            },
        ],
        "solution": (
            "fname = input()\n"
            "target = input()\n"
            "matches = []\n"
            "with open(fname) as f:\n"
            "    for line in f:\n"
            "        name, pos = line.strip().split(',')\n"
            "        if pos == target:\n"
            "            matches.append(name)\n"
            "print(f'Players at {target}: {len(matches)}')\n"
            "print(f'Names: {\", \".join(matches) if matches else \"(none)\"}')"
        ),
    },
    {
        "id": "Ch8-P16",
        "chapter": 8,
        "topic": "File I/O & CSV",
        "title": "CSV Reader with Header Skip & Top Student",
        "points": 5,
        "prompt": (
            "Read a CSV filename and a minimum average (float). Header is 'name,midterm,final'.\n"
            "Use csv.reader(), skip the header, compute (midterm + final) / 2, and print:\n"
            "  At or above <min>: <count>\n"
            "  Highest average: <name or (none)>"
        ),
        "mode": "file_stdio",
        "starter": "import csv\n",
        "tests": [
            {
                "files": {"grades1.csv": "name,midterm,final\nPetra,85,78\nSam,99,100\nJo,55,61\nLee,90,85\n"},
                "inputs": ["grades1.csv", "87.5"],
                "expected": "At or above 87.5: 2\nHighest average: Sam",
            },
            {
                "files": {"grades2.csv": "name,midterm,final\n"},
                "inputs": ["grades2.csv", "60.5"],
                "expected": "At or above 60.5: 0\nHighest average: (none)",
            },
        ],
        "solution": (
            "import csv\n"
            "fname = input()\n"
            "minimum = float(input())\n"
            "count = 0\n"
            "best_avg = -1.0\n"
            "best_name = '(none)'\n"
            "with open(fname) as f:\n"
            "    first = True\n"
            "    for row in csv.reader(f):\n"
            "        if first:\n"
            "            first = False\n"
            "            continue\n"
            "        avg = (float(row[1]) + float(row[2])) / 2\n"
            "        if avg >= minimum:\n"
            "            count += 1\n"
            "        if avg > best_avg:\n"
            "            best_avg = avg\n"
            "            best_name = row[0]\n"
            "print(f'At or above {minimum}: {count}')\n"
            "print(f'Highest average: {best_name}')"
        ),
    },
    {
        "id": "Ch8-P19",
        "chapter": 8,
        "topic": "File I/O & CSV",
        "title": "Append Mode ('a') & Re-Read Total",
        "points": 5,
        "prompt": (
            "Read a filename and a new whole-number reading. Append the reading on its own line ('a' mode).\n"
            "Close the file, then re-open it to count all readings and sum them. Print:\n"
            "  Readings: <count>\n"
            "  Total: <sum>"
        ),
        "mode": "file_stdio",
        "starter": "# Append reading then re-read file\n",
        "tests": [
            {
                "files": {"meter1.txt": "120\n135\n"},
                "inputs": ["meter1.txt", "140"],
                "expected": "Readings: 3\nTotal: 395",
            },
            {
                "files": {"meter2.txt": ""},
                "inputs": ["meter2.txt", "50"],
                "expected": "Readings: 1\nTotal: 50",
            },
        ],
        "solution": (
            "fname = input()\n"
            "val = int(input())\n"
            "with open(fname, 'a') as f:\n"
            "    f.write(str(val) + '\\n')\n"
            "count = 0\n"
            "total = 0\n"
            "with open(fname) as f:\n"
            "    for line in f:\n"
            "        count += 1\n"
            "        total += int(line)\n"
            "print(f'Readings: {count}')\n"
            "print(f'Total: {total}')"
        ),
    },
    {
        "id": "Ch8-P24",
        "chapter": 8,
        "topic": "File I/O & CSV",
        "title": "File-Reading Function with readline()",
        "points": 5,
        "prompt": (
            "Define low_high(file_name) that reads a non-empty file of floats (using readline() for the first,\n"
            "then looping over the rest) and returns (lowest, highest). Read filename and unit, then print:\n"
            "  Lowest: <low:.1f> <unit>\n"
            "  Highest: <high:.1f> <unit>"
        ),
        "mode": "file_stdio",
        "starter": "def low_high(file_name):\n    pass\n",
        "tests": [
            {
                "files": {"temps3.txt": "61.5\n58.3\n70\n66.4\n"},
                "inputs": ["temps3.txt", "degrees"],
                "expected": "Lowest: 58.3 degrees\nHighest: 70.0 degrees",
            },
            {
                "files": {"temps4.txt": "72.4\n"},
                "inputs": ["temps4.txt", "F"],
                "expected": "Lowest: 72.4 F\nHighest: 72.4 F",
            },
        ],
        "solution": (
            "def low_high(file_name):\n"
            "    with open(file_name) as f:\n"
            "        first = float(f.readline())\n"
            "        low = first\n"
            "        high = first\n"
            "        for line in f:\n"
            "            val = float(line)\n"
            "            if val < low:\n"
            "                low = val\n"
            "            if val > high:\n"
            "                high = val\n"
            "    return low, high\n\n"
            "fname = input()\n"
            "unit = input()\n"
            "lo, hi = low_high(fname)\n"
            "print(f'Lowest: {lo:.1f} {unit}')\n"
            "print(f'Highest: {hi:.1f} {unit}')"
        ),
    },

    # --- CHAPTER 9 ---
    {
        "id": "Ch9-P9",
        "chapter": 9,
        "topic": "Classes & Dunder Methods",
        "title": "Class Attribute Tax Rate (Item)",
        "points": 5,
        "prompt": (
            "Write class Item with class attribute tax_rate = 0.07.\n"
            "__init__(self, price) stores self.price; total(self) returns price * (1 + self.tax_rate).\n"
            "(Only write class Item; the grading harness runs below your class.)"
        ),
        "mode": "harness",
        "starter": "class Item:\n    pass\n",
        "harness": (
            "item = Item(float(input()))\n"
            "print(f'Total: {item.total():.2f}')\n"
            "Item.tax_rate = float(input())\n"
            "print(f'New total: {item.total():.2f}')"
        ),
        "tests": [
            {"inputs": ["20", "0.05"], "expected": "Total: 21.40\nNew total: 21.00"},
            {"inputs": ["9.99", "0.1"], "expected": "Total: 10.69\nNew total: 10.99"},
        ],
        "solution": (
            "class Item:\n"
            "    tax_rate = 0.07\n\n"
            "    def __init__(self, price):\n"
            "        self.price = price\n\n"
            "    def total(self):\n"
            "        return self.price * (1 + self.tax_rate)"
        ),
    },
    {
        "id": "Ch9-P13",
        "chapter": 9,
        "topic": "Classes & Dunder Methods",
        "title": "Internal Helper Method _hours() (Shift)",
        "points": 5,
        "prompt": (
            "Write class Shift taking start and end (0-23). Internal method _hours(self) computes duration\n"
            "(adding 24 if end < start). pay(self, rate) returns self._hours() * rate;\n"
            "summary(self) returns '<start>:00 to <end>:00, <hours> hours'."
        ),
        "mode": "harness",
        "starter": "class Shift:\n    pass\n",
        "harness": (
            "s = Shift(int(input()), int(input()))\n"
            "print(s.summary())\n"
            "print(f'Pay: ${s.pay(15):.2f}')"
        ),
        "tests": [
            {"inputs": ["9", "17"], "expected": "9:00 to 17:00, 8 hours\nPay: $120.00"},
            {"inputs": ["22", "6"], "expected": "22:00 to 6:00, 8 hours\nPay: $120.00"},
        ],
        "solution": (
            "class Shift:\n"
            "    def __init__(self, start, end):\n"
            "        self.start = start\n"
            "        self.end = end\n\n"
            "    def _hours(self):\n"
            "        if self.end < self.start:\n"
            "            return self.end + 24 - self.start\n"
            "        return self.end - self.start\n\n"
            "    def pay(self, rate):\n"
            "        return self._hours() * rate\n\n"
            "    def summary(self):\n"
            "        return f'{self.start}:00 to {self.end}:00, {self._hours()} hours'"
        ),
    },
    {
        "id": "Ch9-P17",
        "chapter": 9,
        "topic": "Classes & Dunder Methods",
        "title": "Rich Comparisons & __str__ (Time)",
        "points": 5,
        "prompt": (
            "Write class Time(hours, minutes) implementing:\n"
            "  __lt__(self, other), __eq__(self, other), and __str__(self) returning 'H:MM' (:02d)."
        ),
        "mode": "harness",
        "starter": "class Time:\n    pass\n",
        "harness": (
            "arrival = Time(int(input()), int(input()))\n"
            "start = Time(9, 30)\n"
            "print(f'Arrived at {arrival}, early: {arrival < start}')\n"
            "print(f'Right on time: {arrival == start}')"
        ),
        "tests": [
            {"inputs": ["9", "5"], "expected": "Arrived at 9:05, early: True\nRight on time: False"},
            {"inputs": ["9", "30"], "expected": "Arrived at 9:30, early: False\nRight on time: True"},
        ],
        "solution": (
            "class Time:\n"
            "    def __init__(self, hours, minutes):\n"
            "        self.hours = hours\n"
            "        self.minutes = minutes\n\n"
            "    def __lt__(self, other):\n"
            "        if self.hours != other.hours:\n"
            "            return self.hours < other.hours\n"
            "        return self.minutes < other.minutes\n\n"
            "    def __eq__(self, other):\n"
            "        return self.hours == other.hours and self.minutes == other.minutes\n\n"
            "    def __str__(self):\n"
            "        return f'{self.hours}:{self.minutes:02d}'"
        ),
    },
    {
        "id": "Ch9-P20",
        "chapter": 9,
        "topic": "Classes & Dunder Methods",
        "title": "Operator Overloading __add__ (Duration)",
        "points": 5,
        "prompt": (
            "Write class Duration(hours, minutes). __add__(self, other) returns a NEW Duration\n"
            "carrying 60+ minutes into hours without modifying self. __str__ returns 'Hh MMm' (:02d)."
        ),
        "mode": "harness",
        "starter": "class Duration:\n    pass\n",
        "harness": (
            "trip = Duration(int(input()), int(input()))\n"
            "layover = Duration(1, 45)\n"
            "print(f'Trip plus layover: {trip + layover}')\n"
            "print(f'Trip unchanged: {trip}')"
        ),
        "tests": [
            {"inputs": ["2", "10"], "expected": "Trip plus layover: 3h 55m\nTrip unchanged: 2h 10m"},
            {"inputs": ["4", "15"], "expected": "Trip plus layover: 6h 00m\nTrip unchanged: 4h 15m"},
        ],
        "solution": (
            "class Duration:\n"
            "    def __init__(self, hours, minutes):\n"
            "        self.hours = hours\n"
            "        self.minutes = minutes\n\n"
            "    def __add__(self, other):\n"
            "        h = self.hours + other.hours\n"
            "        m = self.minutes + other.minutes\n"
            "        if m >= 60:\n"
            "            h += 1\n"
            "            m -= 60\n"
            "        return Duration(h, m)\n\n"
            "    def __str__(self):\n"
            "        return f'{self.hours}h {self.minutes:02d}m'"
        ),
    },

    # --- CHAPTER 10 ---
    {
        "id": "Ch10-P5",
        "chapter": 10,
        "topic": "Inheritance",
        "title": "Derived Constructor & Inherited Method Loop (Allowance)",
        "points": 5,
        "prompt": (
            "Given Wallet(owner) with deposit(amount) and show(), write Allowance(Wallet):\n"
            "__init__(self, owner, weekly) calls Wallet.__init__(self, owner) and stores weekly.\n"
            "pay_weeks(self, weeks) loops weeks times calling self.deposit(self.weekly)."
        ),
        "mode": "harness",
        "starter": "class Allowance(Wallet):\n    pass\n",
        "harness": (
            "class Wallet:\n"
            "    def __init__(self, owner):\n"
            "        self.owner = owner\n"
            "        self.balance = 0\n"
            "    def deposit(self, amount):\n"
            "        self.balance += amount\n"
            "    def show(self):\n"
            "        print(f'{self.owner} has ${self.balance:,}')\n\n"
            "{USER_CODE}\n\n"
            "w = int(input())\n"
            "wks = int(input())\n"
            "kid = Allowance('Jordan', w)\n"
            "kid.pay_weeks(wks)\n"
            "kid.show()\n"
            "kid.pay_weeks(1)\n"
            "kid.show()"
        ),
        "tests": [
            {"inputs": ["15", "4"], "expected": "Jordan has $60\nJordan has $75"},
            {"inputs": ["20", "0"], "expected": "Jordan has $0\nJordan has $20"},
        ],
        "solution": (
            "class Allowance(Wallet):\n"
            "    def __init__(self, owner, weekly):\n"
            "        Wallet.__init__(self, owner)\n"
            "        self.weekly = weekly\n\n"
            "    def pay_weeks(self, weeks):\n"
            "        for _ in range(weeks):\n"
            "            self.deposit(self.weekly)"
        ),
    },
    {
        "id": "Ch10-P10",
        "chapter": 10,
        "topic": "Inheritance",
        "title": "Extending Base Method (Contractor)",
        "points": 5,
        "prompt": (
            "Given Employee(name) with log(hours) and show(), write Contractor(Employee):\n"
            "__init__(self, name, rate) calls Employee.__init__(self, name) and stores rate.\n"
            "Override show(self) to call Employee.show(self), then print 'Invoice: $<hours*rate:,.2f>'."
        ),
        "mode": "harness",
        "starter": "class Contractor(Employee):\n    pass\n",
        "harness": (
            "class Employee:\n"
            "    def __init__(self, name):\n"
            "        self.name = name\n"
            "        self.hours = 0\n"
            "    def log(self, hours):\n"
            "        self.hours += hours\n"
            "    def show(self):\n"
            "        print(f'{self.name} worked {self.hours} hours')\n\n"
            "{USER_CODE}\n\n"
            "h = int(input())\n"
            "r = float(input())\n"
            "c = Contractor('Dana', r)\n"
            "c.log(h)\n"
            "c.show()"
        ),
        "tests": [
            {"inputs": ["40", "22.5"], "expected": "Dana worked 40 hours\nInvoice: $900.00"},
            {"inputs": ["120", "31.75"], "expected": "Dana worked 120 hours\nInvoice: $3,810.00"},
        ],
        "solution": (
            "class Contractor(Employee):\n"
            "    def __init__(self, name, rate):\n"
            "        Employee.__init__(self, name)\n"
            "        self.rate = rate\n\n"
            "    def show(self):\n"
            "        Employee.show(self)\n"
            "        print(f'Invoice: ${self.hours * self.rate:,.2f}')"
        ),
    },
    {
        "id": "Ch10-P14",
        "chapter": 10,
        "topic": "Inheritance",
        "title": "Multi-Level Inheritance (StudentChecking)",
        "points": 5,
        "prompt": (
            "Given Account -> Checking, write StudentChecking(Checking) with no __init__.\n"
            "Override fee(self): return 0.0 if self.balance >= 500 else Account.fee(self) / 2."
        ),
        "mode": "harness",
        "starter": "class StudentChecking(Checking):\n    pass\n",
        "harness": (
            "class Account:\n"
            "    def __init__(self, owner, balance):\n"
            "        self.owner = owner\n"
            "        self.balance = balance\n"
            "    def fee(self):\n"
            "        return 5.0\n\n"
            "class Checking(Account):\n"
            "    def __init__(self, owner, balance):\n"
            "        Account.__init__(self, owner, balance)\n"
            "        self.checks = 0\n"
            "    def write_check(self):\n"
            "        self.checks += 1\n\n"
            "{USER_CODE}\n\n"
            "owner = input()\n"
            "bal = float(input())\n"
            "acct = StudentChecking(owner, bal)\n"
            "acct.write_check()\n"
            "print(f'{acct.owner}, checks written: {acct.checks}')\n"
            "print(f'Monthly fee: ${acct.fee():.2f}')"
        ),
        "tests": [
            {"inputs": ["Ana", "500"], "expected": "Ana, checks written: 1\nMonthly fee: $0.00"},
            {"inputs": ["Ben", "499.5"], "expected": "Ben, checks written: 1\nMonthly fee: $2.50"},
        ],
        "solution": (
            "class StudentChecking(Checking):\n"
            "    def fee(self):\n"
            "        if self.balance >= 500:\n"
            "            return 0.0\n"
            "        return Account.fee(self) / 2"
        ),
    },
    {
        "id": "Ch10-P15",
        "chapter": 10,
        "topic": "Inheritance",
        "title": "Multiple Inheritance & MRO (ClearanceItem)",
        "points": 5,
        "prompt": (
            "Derive ClearanceItem(Product, DiscountMixin) with no __init__.\n"
            "Add final_tag(self, percent) returning '<name>: $<sale_price:.2f> after <percent>% off'."
        ),
        "mode": "harness",
        "starter": "class ClearanceItem(Product, DiscountMixin):\n    pass\n",
        "harness": (
            "class Product:\n"
            "    def __init__(self, name, price):\n"
            "        self.name = name\n"
            "        self.price = price\n"
            "    def tag(self):\n"
            "        return f'{self.name}: ${self.price:.2f}'\n\n"
            "class DiscountMixin:\n"
            "    def sale_price(self, percent):\n"
            "        return self.price * (100 - percent) / 100\n"
            "    def tag(self):\n"
            "        return f'On sale: {self.name}'\n\n"
            "{USER_CODE}\n\n"
            "p = float(input())\n"
            "pct = int(input())\n"
            "item = ClearanceItem('Desk lamp', p)\n"
            "print(item.tag())\n"
            "print(item.final_tag(pct))"
        ),
        "tests": [
            {"inputs": ["39.99", "25"], "expected": "Desk lamp: $39.99\nDesk lamp: $29.99 after 25% off"},
            {"inputs": ["12.5", "40"], "expected": "Desk lamp: $12.50\nDesk lamp: $7.50 after 40% off"},
        ],
        "solution": (
            "class ClearanceItem(Product, DiscountMixin):\n"
            "    def final_tag(self, percent):\n"
            "        return f'{self.name}: ${self.sale_price(percent):.2f} after {percent}% off'"
        ),
    },

    # --- CHAPTER 11 ---
    {
        "id": "Ch11-P8",
        "chapter": 11,
        "topic": "Exceptions",
        "title": "Catching KeyError & ValueError",
        "points": 5,
        "prompt": (
            "Given prices = {'tea': 2.25, 'coffee': 2.75, 'cocoa': 3.5}, inside a try block read drink (str)\n"
            "and cups (int), print 'Cost: $<total:.2f>'. Catch KeyError -> 'Not on the menu.'\n"
            "Catch ValueError -> 'Cups must be a whole number.' Always print 'Next customer.' after try."
        ),
        "mode": "stdio",
        "starter": "prices = {'tea': 2.25, 'coffee': 2.75, 'cocoa': 3.5}\ntry:\n    pass\n",
        "tests": [
            {"inputs": ["cocoa", "3"], "expected": "Cost: $10.50\nNext customer."},
            {"inputs": ["juice", "2"], "expected": "Not on the menu.\nNext customer."},
            {"inputs": ["tea", "two"], "expected": "Cups must be a whole number.\nNext customer."},
        ],
        "solution": (
            "prices = {'tea': 2.25, 'coffee': 2.75, 'cocoa': 3.5}\n"
            "try:\n"
            "    drink = input()\n"
            "    cups = int(input())\n"
            "    print(f'Cost: ${prices[drink] * cups:.2f}')\n"
            "except KeyError:\n"
            "    print('Not on the menu.')\n"
            "except ValueError:\n"
            "    print('Cups must be a whole number.')\n"
            "print('Next customer.')"
        ),
    },
    {
        "id": "Ch11-P14",
        "chapter": 11,
        "topic": "Exceptions",
        "title": "finally Block & Read Counter",
        "points": 5,
        "prompt": (
            "Set read = 0 before try. Inside try, read width (float) -> read += 1, then length (float) -> read += 1,\n"
            "and print 'Area: <w*l:.1f>'. Catch ValueError -> 'Enter numbers only.'\n"
            "In finally, print 'Values read: <read>'."
        ),
        "mode": "stdio",
        "starter": "read = 0\ntry:\n    pass\n",
        "tests": [
            {"inputs": ["12.5", "10"], "expected": "Area: 125.0\nValues read: 2"},
            {"inputs": ["wide"], "expected": "Enter numbers only.\nValues read: 0"},
            {"inputs": ["12.5", "long"], "expected": "Enter numbers only.\nValues read: 1"},
        ],
        "solution": (
            "read = 0\n"
            "try:\n"
            "    w = float(input())\n"
            "    read += 1\n"
            "    l = float(input())\n"
            "    read += 1\n"
            "    print(f'Area: {w * l:.1f}')\n"
            "except ValueError:\n"
            "    print('Enter numbers only.')\n"
            "finally:\n"
            "    print(f'Values read: {read}')"
        ),
    },
    {
        "id": "Ch11-P18",
        "chapter": 11,
        "topic": "Exceptions",
        "title": "Custom Exception with self.value (LowBalanceError)",
        "points": 5,
        "prompt": (
            "Define LowBalanceError(Exception) with __init__(self, value) setting self.value = value.\n"
            "Inside try, read balance (float) and price (float). If price > balance, raise LowBalanceError(price - balance).\n"
            "Otherwise print 'Balance left: $<bal-price:.2f>'. Catch LowBalanceError as excpt -> 'Short by $<excpt.value:.2f>'.\n"
            "Catch ValueError -> 'Amounts must be numbers.' Always print 'Card returned.' after try."
        ),
        "mode": "stdio",
        "starter": "class LowBalanceError(Exception):\n    pass\n",
        "tests": [
            {"inputs": ["25", "25"], "expected": "Balance left: $0.00\nCard returned."},
            {"inputs": ["25", "31.75"], "expected": "Short by $6.75\nCard returned."},
            {"inputs": ["free"], "expected": "Amounts must be numbers.\nCard returned."},
        ],
        "solution": (
            "class LowBalanceError(Exception):\n"
            "    def __init__(self, value):\n"
            "        self.value = value\n\n"
            "try:\n"
            "    bal = float(input())\n"
            "    price = float(input())\n"
            "    if price > bal:\n"
            "        raise LowBalanceError(price - bal)\n"
            "    print(f'Balance left: ${bal - price:.2f}')\n"
            "except LowBalanceError as excpt:\n"
            "    print(f'Short by ${excpt.value:.2f}')\n"
            "except ValueError:\n"
            "    print('Amounts must be numbers.')\n"
            "print('Card returned.')"
        ),
    },
    {
        "id": "Ch11-P20",
        "chapter": 11,
        "topic": "Exceptions",
        "title": "try/except Inside a Loop",
        "points": 5,
        "prompt": (
            "Read a label (str) and a line of space-separated tokens. Loop over split() tokens:\n"
            "inside try, convert with int() and add to total; on ValueError, increment skipped (print nothing).\n"
            "After loop, print:\n"
            "  <label> total: <total>\n"
            "  Skipped: <skipped>"
        ),
        "mode": "stdio",
        "starter": "# Read label and space-separated tokens\n",
        "tests": [
            {"inputs": ["Week 1", "4 x 10 2.5 6"], "expected": "Week 1 total: 20\nSkipped: 2"},
            {"inputs": ["Week 2", "7 8"], "expected": "Week 2 total: 15\nSkipped: 0"},
        ],
        "solution": (
            "label = input()\n"
            "tokens = input().split()\n"
            "total = 0\n"
            "skipped = 0\n"
            "for tok in tokens:\n"
            "    try:\n"
            "        total += int(tok)\n"
            "    except ValueError:\n"
            "        skipped += 1\n"
            "print(f'{label} total: {total}')\n"
            "print(f'Skipped: {skipped}')"
        ),
    },
]

# Enrich questions with visible base class snippet for UI rendering
for q in QUESTION_BANK:
    if q["mode"] == "harness" and "{USER_CODE}" in q["harness"]:
        q["base_preview"] = q["harness"].split("{USER_CODE}")[0].strip()
    elif q["mode"] == "harness":
        q["base_preview"] = q["harness"].strip()
    else:
        q["base_preview"] = ""


# ==============================================================================
# SAFE MULTI-USER EXECUTION ENGINE (ISOLATED SUBPROCESS + TIMEOUT)
# ==============================================================================
RUNNER_WRAPPER = r"""
import io, json
from contextlib import redirect_stdout
from unittest.mock import patch

with open("__test_meta__.json", "r", encoding="utf-8") as f:
    meta = json.load(f)

inputs = iter(meta["inputs"])
def fake_input(prompt=""):
    try:
        return next(inputs)
    except StopIteration:
        raise EOFError("Program asked for more inputs than expected.")

out = io.StringIO()
try:
    with patch("builtins.input", side_effect=fake_input), redirect_stdout(out):
        exec(compile(meta["code"], "<student_submission>", "exec"), {"__name__": "__main__"})
    print(json.dumps({"ok": True, "stdout": out.getvalue()}))
except Exception as exc:
    print(json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}"}))
"""


def evaluate_submission(question_id: str, user_code: str) -> dict:
    question = next((q for q in QUESTION_BANK if q["id"] == question_id), None)
    if not question:
        return {"error": "Question not found."}

    if question["mode"] == "harness":
        harness = question["harness"]
        full_code = (
            harness.replace("{USER_CODE}", user_code)
            if "{USER_CODE}" in harness
            else f"{user_code}\n\n{harness}"
        )
    else:
        full_code = user_code

    results = []
    all_passed = True

    for idx, test in enumerate(question["tests"], start=1):
        with tempfile.TemporaryDirectory() as tmpdir:
            for fname, content in test.get("files", {}).items():
                with open(os.path.join(tmpdir, fname), "w", encoding="utf-8") as f:
                    f.write(content)

            meta_path = os.path.join(tmpdir, "__test_meta__.json")
            runner_path = os.path.join(tmpdir, "__runner__.py")

            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump({"inputs": test["inputs"], "code": full_code}, f)
            with open(runner_path, "w", encoding="utf-8") as f:
                f.write(RUNNER_WRAPPER)

            try:
                proc = subprocess.run(
                    [sys.executable, "__runner__.py"],
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=3.0,
                )
                expected = test["expected"].rstrip("\n")
                if proc.returncode != 0:
                    all_passed = False
                    actual = proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "Runtime Error"
                    passed = False
                else:
                    payload = json.loads(proc.stdout.strip().splitlines()[-1])
                    if payload["ok"]:
                        actual = payload["stdout"].rstrip("\n")
                        passed = actual == expected
                    else:
                        actual = payload["error"]
                        passed = False
                    if not passed:
                        all_passed = False
            except subprocess.TimeoutExpired:
                all_passed = False
                expected = test["expected"].rstrip("\n")
                actual = "TimeoutError: Code took longer than 3 seconds (check for infinite loops)."
                passed = False

            results.append({
                "case": idx,
                "inputs": test["inputs"],
                "files": test.get("files", {}),
                "expected": expected,
                "actual": actual,
                "passed": passed,
            })

    return {
        "question_id": question_id,
        "all_passed": all_passed,
        "results": results,
    }


# ==============================================================================
# PEAR ASSESSMENT STYLE FRONTEND (RAW STRING TO PRESERVE JS ESCAPES)
# ==============================================================================
HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>COMP 163 | Python Cumulative Assessment</title>
<style>
  :root {
    --bg: #f4f6f9;
    --surface: #ffffff;
    --border: #dce1e8;
    --primary: #1a73e8;
    --primary-dark: #1557b0;
    --pear: #2e7d32;
    --pear-light: #e8f5e9;
    --danger: #c62828;
    --danger-light: #ffebee;
    --warn: #ef6c00;
    --warn-light: #fff3e0;
    --text: #1e293b;
    --muted: #64748b;
    --code-bg: #0f172a;
    --code-fg: #e2e8f0;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); height: 100vh; display: flex; flex-direction: column; }

  header {
    background: #1e293b; color: #fff; padding: 10px 20px;
    display: flex; align-items: center; justify-content: space-between;
    border-bottom: 3px solid #4caf50;
  }
  .brand { display: flex; align-items: center; gap: 12px; }
  .badge-pear { background: #4caf50; color: #0f172a; font-weight: 800; padding: 4px 10px; border-radius: 6px; font-size: 13px; letter-spacing: 0.5px; }
  .title-text { font-weight: 600; font-size: 16px; }
  .controls { display: flex; align-items: center; gap: 12px; }
  .timer { background: #334155; padding: 6px 12px; border-radius: 6px; font-family: monospace; font-size: 15px; font-weight: 600; }
  button { cursor: pointer; border: none; border-radius: 6px; font-weight: 600; font-size: 13px; padding: 8px 14px; transition: 0.15s; }
  .btn-nav { background: #334155; color: #fff; }
  .btn-nav:hover { background: #475569; }
  .btn-submit-exam { background: #4caf50; color: #0f172a; font-weight: 700; }
  .btn-submit-exam:hover { background: #66bb6a; }
  .btn-primary { background: var(--primary); color: #fff; }
  .btn-primary:hover { background: var(--primary-dark); }
  .btn-outline { background: #fff; border: 1px solid var(--border); color: var(--text); }
  .btn-outline:hover { background: #f8fafc; }
  .btn-flag.active { background: var(--warn-light); color: var(--warn); border-color: var(--warn); }

  .workspace { display: flex; flex: 1; overflow: hidden; }

  aside {
    width: 250px; background: var(--surface); border-right: 1px solid var(--border);
    display: flex; flex-direction: column; padding: 16px; overflow-y: auto;
  }
  .aside-title { font-size: 12px; text-transform: uppercase; letter-spacing: 0.8px; color: var(--muted); font-weight: 700; margin-bottom: 10px; }
  .q-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin-bottom: 18px; }
  .q-tile {
    aspect-ratio: 1; display: flex; align-items: center; justify-content: center;
    border: 1.5px solid var(--border); border-radius: 6px; font-weight: 700; font-size: 13px;
    background: #fff; position: relative; cursor: pointer;
  }
  .q-tile.current { border-color: var(--primary); box-shadow: 0 0 0 2px rgba(26,115,232,0.25); }
  .q-tile.passed { background: var(--pear-light); border-color: var(--pear); color: var(--pear); }
  .q-tile.attempted { background: var(--danger-light); border-color: var(--danger); color: var(--danger); }
  .q-tile.flagged::after {
    content: ""; position: absolute; top: 3px; right: 3px; width: 7px; height: 7px;
    background: var(--warn); border-radius: 50%;
  }
  .legend { font-size: 12px; color: var(--muted); display: flex; flex-direction: column; gap: 6px; border-top: 1px solid var(--border); padding-top: 12px; }
  .legend-item { display: flex; align-items: center; gap: 8px; }
  .dot { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }

  .content-area { flex: 1; display: grid; grid-template-columns: 1fr 1.15fr; overflow: hidden; }
  .panel { padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 14px; }
  .prompt-panel { background: var(--surface); border-right: 1px solid var(--border); }
  .editor-panel { background: #f8fafc; }

  .meta-bar { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px; }
  .chip { background: #e2e8f0; color: #334155; padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }
  .chip-ch { background: #dbeafe; color: #1e40af; }
  h2 { font-size: 19px; color: #0f172a; }
  .prompt-box {
    background: #f8fafc; border: 1px solid var(--border); border-radius: 8px;
    padding: 14px; white-space: pre-wrap; line-height: 1.55; font-size: 14px;
  }
  pre.code-sample {
    background: var(--code-bg); color: var(--code-fg); padding: 12px; border-radius: 8px;
    font-family: "SFMono-Regular", Consolas, monospace; font-size: 12.5px; overflow-x: auto; line-height: 1.45;
  }

  .editor-header { display: flex; justify-content: space-between; align-items: center; }
  textarea#codeEditor {
    width: 100%; min-height: 270px; flex: 1; background: var(--code-bg); color: #f8fafc;
    font-family: "SFMono-Regular", Consolas, monospace; font-size: 14px; line-height: 1.5;
    padding: 14px; border-radius: 8px; border: 1px solid #334155; resize: vertical; tab-size: 4;
  }
  .action-bar { display: flex; gap: 10px; flex-wrap: wrap; }

  .results-box { display: flex; flex-direction: column; gap: 10px; }
  .test-card { border-radius: 8px; border: 1px solid var(--border); background: #fff; overflow: hidden; }
  .test-header { padding: 8px 12px; font-weight: 700; font-size: 13px; display: flex; justify-content: space-between; }
  .test-header.pass { background: var(--pear-light); color: var(--pear); }
  .test-header.fail { background: var(--danger-light); color: var(--danger); }
  .test-body { padding: 10px 12px; font-size: 12.5px; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
  .io-block { background: #f1f5f9; padding: 8px; border-radius: 6px; font-family: monospace; white-space: pre-wrap; }

  .modal-backdrop {
    position: fixed; inset: 0; background: rgba(15, 23, 42, 0.7);
    display: none; align-items: center; justify-content: center; z-index: 50;
  }
  .modal {
    background: #fff; width: 680px; max-width: 92vw; max-height: 88vh; overflow-y: auto;
    border-radius: 12px; padding: 24px; box-shadow: 0 20px 40px rgba(0,0,0,0.3);
  }
  table.report { width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 14px; }
  table.report th, table.report td { border-bottom: 1px solid var(--border); padding: 10px; text-align: left; }
  table.report th { background: #f8fafc; }
</style>
</head>
<body>

<header>
  <div class="brand">
    <span class="badge-pear">PEAR-STYLE IDE</span>
    <span class="title-text">COMP 163 Cumulative Coding Assessment (Ch. 6–11)</span>
  </div>
  <div class="controls">
    <span class="timer" id="timerDisplay">00:00</span>
    <button class="btn-nav" onclick="prevQuestion()">&larr; Prev</button>
    <button class="btn-nav" onclick="nextQuestion()">Next &rarr;</button>
    <button class="btn-submit-exam" onclick="openSummary()">Submit Assessment</button>
  </div>
</header>

<div class="workspace">
  <aside>
    <div class="aside-title">Question Navigator (20 Items)</div>
    <div class="q-grid" id="qGrid"></div>
    <div class="legend">
      <div class="legend-item"><span class="dot" style="background:var(--pear-light);border:1px solid var(--pear)"></span> All Test Cases Passed</div>
      <div class="legend-item"><span class="dot" style="background:var(--danger-light);border:1px solid var(--danger)"></span> Attempted / Needs Fix</div>
      <div class="legend-item"><span class="dot" style="background:#fff;border:1px solid var(--border)"></span> Unanswered</div>
      <div class="legend-item"><span class="dot" style="background:var(--warn)"></span> Flagged for Review</div>
    </div>
    <div style="margin-top:auto; padding-top:16px;">
      <button class="btn-outline" style="width:100%" onclick="newExam()">New Random 20-Q Draw</button>
    </div>
  </aside>

  <div class="content-area">
    <div class="panel prompt-panel">
      <div class="meta-bar">
        <div>
          <span class="chip chip-ch" id="qChapter">Chapter 6</span>
          <span class="chip" id="qId">Ch6-P11</span>
          <span class="chip" id="qPoints">5 pts</span>
        </div>
        <button class="btn-outline btn-flag" id="flagBtn" onclick="toggleFlag()">&#9873; Flag for Review</button>
      </div>
      <h2 id="qTitle">Question Title</h2>
      <div class="prompt-box" id="qPrompt"></div>

      <div id="baseCodeSection" style="display:none;">
        <div class="aside-title" style="margin-bottom:6px;">Provided Base Code (Do Not Rewrite)</div>
        <pre class="code-sample" id="qBaseCode"></pre>
      </div>

      <div>
        <div class="aside-title" style="margin-bottom:6px;">Sample Run 1</div>
        <pre class="code-sample" id="qSample"></pre>
      </div>
    </div>

    <div class="panel editor-panel">
      <div class="editor-header">
        <span class="aside-title" style="margin:0;">Python 3 Solution Editor</span>
        <span style="font-size:12px; color:var(--muted);">Tab inserts 4 spaces</span>
      </div>
      <textarea id="codeEditor" spellcheck="false" placeholder="Write your Python solution here..."></textarea>
      <div class="action-bar">
        <button class="btn-primary" onclick="runCode()">&#9654; Run &amp; Grade All Test Cases</button>
        <button class="btn-outline" onclick="resetStarter()">Reset Starter</button>
        <button class="btn-outline" onclick="toggleSolution()">Show Reference Solution</button>
      </div>
      <div id="solutionBox" style="display:none;">
        <div class="aside-title" style="margin-bottom:6px; color:var(--pear);">Reference Solution</div>
        <pre class="code-sample" id="qSolution"></pre>
      </div>
      <div class="results-box" id="resultsBox"></div>
    </div>
  </div>
</div>

<div class="modal-backdrop" id="summaryModal">
  <div class="modal">
    <div style="display:flex; justify-content:space-between; align-items:center;">
      <h2>Assessment Score &amp; Standards Mastery Report</h2>
      <button class="btn-outline" onclick="closeSummary()">Close</button>
    </div>
    <p style="margin-top:8px; color:var(--muted);" id="overallSummary"></p>
    <table class="report">
      <thead>
        <tr>
          <th>Chapter / Standard</th>
          <th>Questions</th>
          <th>Passed</th>
          <th>Mastery</th>
        </tr>
      </thead>
      <tbody id="masteryBody"></tbody>
    </table>
    <div style="display:flex; gap:10px; justify-content:flex-end;">
      <button class="btn-outline" onclick="exportReport()">Download JSON Report</button>
      <button class="btn-primary" onclick="closeSummary()">Continue Practicing</button>
    </div>
  </div>
</div>

<script>
  let questions = [];
  let currentIdx = 0;
  let state = {};
  let secondsElapsed = 0;

  setInterval(() => {
    secondsElapsed++;
    const m = String(Math.floor(secondsElapsed / 60)).padStart(2, '0');
    const s = String(secondsElapsed % 60).padStart(2, '0');
    document.getElementById('timerDisplay').textContent = `${m}:${s}`;
  }, 1000);

  document.getElementById('codeEditor').addEventListener('keydown', function(e) {
    if (e.key === 'Tab') {
      e.preventDefault();
      const start = this.selectionStart;
      const end = this.selectionEnd;
      this.value = this.value.substring(0, start) + '    ' + this.value.substring(end);
      this.selectionStart = this.selectionEnd = start + 4;
    }
  });

  document.getElementById('codeEditor').addEventListener('input', function() {
    const q = questions[currentIdx];
    if (q) state[q.id].code = this.value;
  });

  async function newExam() {
    const res = await fetch('/api/quiz');
    questions = await res.json();
    currentIdx = 0;
    secondsElapsed = 0;
    state = {};
    questions.forEach(q => {
      state[q.id] = { code: q.starter || '', status: 'unanswered', flagged: false, results: [] };
    });
    renderGrid();
    loadQuestion(0);
  }

  function renderGrid() {
    const grid = document.getElementById('qGrid');
    grid.innerHTML = '';
    questions.forEach((q, i) => {
      const st = state[q.id];
      const div = document.createElement('div');
      div.className = 'q-tile'
        + (i === currentIdx ? ' current' : '')
        + (st.status === 'passed' ? ' passed' : '')
        + (st.status === 'attempted' ? ' attempted' : '')
        + (st.flagged ? ' flagged' : '');
      div.textContent = i + 1;
      div.onclick = () => loadQuestion(i);
      grid.appendChild(div);
    });
  }

  function loadQuestion(idx) {
    currentIdx = idx;
    const q = questions[idx];
    const st = state[q.id];

    document.getElementById('qChapter').textContent = `Chapter ${q.chapter}: ${q.topic}`;
    document.getElementById('qId').textContent = q.id;
    document.getElementById('qPoints').textContent = `${q.points} pts`;
    document.getElementById('qTitle').textContent = `${idx + 1}. ${q.title}`;
    document.getElementById('qPrompt').textContent = q.prompt;

    const baseSec = document.getElementById('baseCodeSection');
    if (q.base_preview) {
      baseSec.style.display = 'block';
      document.getElementById('qBaseCode').textContent = q.base_preview;
    } else {
      baseSec.style.display = 'none';
    }

    const t0 = q.tests[0];
    let sampleText = `Inputs:\n${t0.inputs.join('\n')}\n\nExpected Output:\n${t0.expected}`;
    if (t0.files && Object.keys(t0.files).length > 0) {
      const fNames = Object.keys(t0.files).join(', ');
      sampleText = `Virtual File(s): ${fNames}\n` + sampleText;
    }
    document.getElementById('qSample').textContent = sampleText;

    document.getElementById('codeEditor').value = st.code;
    document.getElementById('qSolution').textContent = q.solution;
    document.getElementById('solutionBox').style.display = 'none';

    const flagBtn = document.getElementById('flagBtn');
    flagBtn.classList.toggle('active', st.flagged);
    flagBtn.innerHTML = st.flagged ? '&#9873; Flagged' : '&#9873; Flag for Review';

    renderResults(st.results);
    renderGrid();
  }

  function prevQuestion() { if (currentIdx > 0) loadQuestion(currentIdx - 1); }
  function nextQuestion() { if (currentIdx < questions.length - 1) loadQuestion(currentIdx + 1); }

  function toggleFlag() {
    const q = questions[currentIdx];
    state[q.id].flagged = !state[q.id].flagged;
    loadQuestion(currentIdx);
  }

  function resetStarter() {
    const q = questions[currentIdx];
    state[q.id].code = q.starter || '';
    document.getElementById('codeEditor').value = state[q.id].code;
  }

  function toggleSolution() {
    const box = document.getElementById('solutionBox');
    box.style.display = box.style.display === 'none' ? 'block' : 'none';
  }

  async function runCode() {
    const q = questions[currentIdx];
    const code = document.getElementById('codeEditor').value;
    state[q.id].code = code;

    const res = await fetch('/api/grade', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question_id: q.id, code })
    });
    const data = await res.json();
    state[q.id].results = data.results;
    state[q.id].status = data.all_passed ? 'passed' : 'attempted';
    renderResults(data.results);
    renderGrid();
  }

  function renderResults(results) {
    const box = document.getElementById('resultsBox');
    box.innerHTML = '';
    if (!results || results.length === 0) return;

    results.forEach(r => {
      const card = document.createElement('div');
      card.className = 'test-card';
      card.innerHTML = `
        <div class="test-header ${r.passed ? 'pass' : 'fail'}">
          <span>Sample Run ${r.case} — Inputs: [${r.inputs.join(', ')}]</span>
          <span>${r.passed ? 'PASSED ✓' : 'FAILED ✗'}</span>
        </div>
        <div class="test-body">
          <div>
            <div style="font-weight:600; margin-bottom:4px;">Expected Output</div>
            <div class="io-block">${escapeHtml(r.expected)}</div>
          </div>
          <div>
            <div style="font-weight:600; margin-bottom:4px;">Your Output</div>
            <div class="io-block">${escapeHtml(r.actual)}</div>
          </div>
        </div>
      `;
      box.appendChild(card);
    });
  }

  function escapeHtml(str) {
    return String(str).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }

  function openSummary() {
    let totalPts = 0, earnedPts = 0, passedCount = 0;
    const byChapter = {};

    questions.forEach(q => {
      const st = state[q.id];
      totalPts += q.points;
      if (!byChapter[q.chapter]) byChapter[q.chapter] = { topic: q.topic, total: 0, passed: 0 };
      byChapter[q.chapter].total++;
      if (st.status === 'passed') {
        earnedPts += q.points;
        passedCount++;
        byChapter[q.chapter].passed++;
      }
    });

    const pct = Math.round((passedCount / questions.length) * 100);
    document.getElementById('overallSummary').textContent =
      `Score: ${earnedPts} / ${totalPts} points (${passedCount} of 20 items passed — ${pct}%) | Time Elapsed: ${document.getElementById('timerDisplay').textContent}`;

    const tbody = document.getElementById('masteryBody');
    tbody.innerHTML = '';
    Object.keys(byChapter).sort((a,b)=>a-b).forEach(ch => {
      const info = byChapter[ch];
      const chPct = Math.round((info.passed / info.total) * 100);
      const badgeColor = chPct >= 75 ? 'var(--pear)' : (chPct >= 50 ? 'var(--warn)' : 'var(--danger)');
      tbody.innerHTML += `
        <tr>
          <td><strong>Chapter ${ch}</strong> — ${info.topic}</td>
          <td>${info.total}</td>
          <td>${info.passed}</td>
          <td style="font-weight:700; color:${badgeColor};">${chPct}%</td>
        </tr>
      `;
    });

    document.getElementById('summaryModal').style.display = 'flex';
  }

  function closeSummary() { document.getElementById('summaryModal').style.display = 'none'; }

  function exportReport() {
    const payload = { timestamp: new Date().toISOString(), questions: questions.map(q => ({ id: q.id, chapter: q.chapter, status: state[q.id].status, code: state[q.id].code })) };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'comp163_assessment_report.json';
    a.click();
  }

  newExam();
</script>
</body>
</html>
"""


# ==============================================================================
# MULTI-THREADED CLOUD HTTP SERVER
# ==============================================================================
class AssessmentHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode("utf-8"))
        elif self.path == "/api/quiz":
            sample = random.sample(QUESTION_BANK, k=20)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(sample).encode("utf-8"))
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/grade":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            result = evaluate_submission(body.get("question_id", ""), body.get("code", ""))
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(result).encode("utf-8"))
        else:
            self.send_error(404)


def main():
    port = int(os.environ.get("PORT", 8163))
    server = ThreadingHTTPServer(("0.0.0.0", port), AssessmentHandler)
    print(f"COMP 163 Assessment Server listening on 0.0.0.0:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
