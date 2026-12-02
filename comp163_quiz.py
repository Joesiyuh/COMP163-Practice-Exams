import io
import os
import random
import sys
import tempfile
import traceback
from contextlib import redirect_stdout
from unittest.mock import patch

# ==============================================================================
# CURATED QUESTION BANK (24 Prompts: 4 per Chapter across Chapters 6-11)
# ==============================================================================
QUESTION_BANK = [
    # --- CHAPTER 6: Strings, Slicing, Formatting, Split/Join ---
    {
        "id": "Ch6-P11",
        "chapter": 6,
        "title": "Deposit & Withdrawal Alignment",
        "prompt": (
            "Ask for a deposit and a withdrawal, both as decimal numbers.\n"
            "Print two lines: label ('Deposit' or 'Withdrawal') left-aligned in a field 12 wide,\n"
            "followed by the amount right-aligned in a field 12 wide with a thousands comma and 2 decimal places."
        ),
        "mode": "stdio",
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
        "title": "File Extension Replacer (rfind)",
        "prompt": (
            "Ask for a file name and a new extension.\n"
            "Using rfind() for the last dot, print two lines:\n"
            "  Extension: <old_ext>\n"
            "  Renamed: <base>.<new_ext>"
        ),
        "mode": "stdio",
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
        "title": "Capitalized Name & Badge Code",
        "prompt": (
            "Ask for a first name and a last name (any mix of capitals).\n"
            "Print two lines:\n"
            "  Name: <First Last> (fixed with capitalize())\n"
            "  Badge: <first 3 of last + first 1 of first, all UPPERCASE>"
        ),
        "mode": "stdio",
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
        "title": "Longest Word & Starting Letter Count",
        "prompt": (
            "Ask for a sentence and a letter.\n"
            "Split the sentence on spaces. Find the longest word (first wins ties) and count words starting with the letter.\n"
            "Print:\n"
            "  Longest: <word>\n"
            "  Starting with <letter>: <count>"
        ),
        "mode": "stdio",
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

    # --- CHAPTER 7: Functions, Defaults, Keyword Args, Tuple Unpacking ---
    {
        "id": "Ch7-P5",
        "chapter": 7,
        "title": "Discount & Sale Price Functions",
        "prompt": (
            "Define discount(price, percent) returning price * percent / 100,\n"
            "and sale_price(price, percent) returning price - discount(price, percent).\n"
            "Read price (float) and percent (int), then print:\n"
            "  You save: $<savings:.2f>\n"
            "  You pay: $<final:.2f>"
        ),
        "mode": "stdio",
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
        "title": "Tiered Shipping Cost",
        "prompt": (
            "Define shipping(weight): <=1 lb costs 5.0; >1 and <=10 lbs costs 5.0 + 1.5*(weight-1);\n"
            ">10 lbs costs 20.0 + 1.0*(weight-10). Use a return in each branch.\n"
            "Read two package weights (floats) and print:\n"
            "  Package 1: $<cost1:.2f>\n"
            "  Package 2: $<cost2:.2f>"
        ),
        "mode": "stdio",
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
        "title": "Box Volume with Default & Keyword Arguments",
        "prompt": (
            "Define box_volume(length, width=1.0, height=1.0) returning length * width * height.\n"
            "Read length (float) and height (float). Call box_volume(length) and box_volume(length, height=height).\n"
            "Print:\n"
            "  Flat box: <v1:.2f>\n"
            "  With height: <v2:.2f>"
        ),
        "mode": "stdio",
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
        "title": "Min/Max Tuple Return & Unpacking",
        "prompt": (
            "Define low_high(numbers) taking a list of numbers and returning (lowest, highest).\n"
            "Read space-separated floats and a unit string. Unpack low_high() and print:\n"
            "  Lowest: <low:.1f> <unit>\n"
            "  Highest: <high:.1f> <unit>"
        ),
        "mode": "stdio",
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

    # --- CHAPTER 8: File I/O, CSV, Modes ('r', 'w', 'a') ---
    {
        "id": "Ch8-P15",
        "chapter": 8,
        "title": "Filter Roster by Position (strip, split, join)",
        "prompt": (
            "Read a filename and a position. Each line in the file is 'Name,position'.\n"
            "Strip each line, split on ',', and collect matching player names. Print:\n"
            "  Players at <pos>: <count>\n"
            "  Names: <comma-space joined names, or (none)>"
        ),
        "mode": "file_stdio",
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
        "title": "CSV Reader with Header Skip & Top Student",
        "prompt": (
            "Read a CSV filename and a minimum average (float). Header is 'name,midterm,final'.\n"
            "Use csv.reader(), skip the header, compute (midterm + final) / 2, and print:\n"
            "  At or above <min>: <count>\n"
            "  Highest average: <name or (none)>"
        ),
        "mode": "file_stdio",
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
        "title": "Append Mode ('a') & Re-Read Total",
        "prompt": (
            "Read a filename and a new whole-number reading. Append the reading on its own line ('a' mode).\n"
            "Close the file, then re-open it to count all readings and sum them. Print:\n"
            "  Readings: <count>\n"
            "  Total: <sum>"
        ),
        "mode": "file_stdio",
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
        "title": "File-Reading Function with readline()",
        "prompt": (
            "Define low_high(file_name) that reads a non-empty file of floats (using readline() for the first,\n"
            "then looping over the rest) and returns (lowest, highest). Read filename and unit, then print:\n"
            "  Lowest: <low:.1f> <unit>\n"
            "  Highest: <high:.1f> <unit>"
        ),
        "mode": "file_stdio",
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

    # --- CHAPTER 9: Classes, __init__, Class Attributes, Magic Methods ---
    {
        "id": "Ch9-P9",
        "chapter": 9,
        "title": "Class Attribute Tax Rate (Item)",
        "prompt": (
            "Write class Item with class attribute tax_rate = 0.07.\n"
            "__init__(self, price) stores self.price; total(self) returns price * (1 + self.tax_rate).\n"
            "(Harness tests Item(price), mutates Item.tax_rate, and prints totals.)"
        ),
        "mode": "harness",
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
        "title": "Internal Helper Method _hours() (Shift)",
        "prompt": (
            "Write class Shift taking start and end (0-23). Internal method _hours(self) computes duration\n"
            "(adding 24 if end < start). pay(self, rate) returns self._hours() * rate;\n"
            "summary(self) returns '<start>:00 to <end>:00, <hours> hours'."
        ),
        "mode": "harness",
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
        "title": "Rich Comparisons & __str__ (Time)",
        "prompt": (
            "Write class Time(hours, minutes) implementing:\n"
            "  __lt__(self, other), __eq__(self, other), and __str__(self) returning 'H:MM' (:02d)."
        ),
        "mode": "harness",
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
        "title": "Operator Overloading __add__ (Duration)",
        "prompt": (
            "Write class Duration(hours, minutes). __add__(self, other) returns a NEW Duration\n"
            "carrying 60+ minutes into hours without modifying self. __str__ returns 'Hh MMm' (:02d)."
        ),
        "mode": "harness",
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

    # --- CHAPTER 10: Inheritance, Method Overriding, Multi-Level & Multiple Inheritance ---
    {
        "id": "Ch10-P5",
        "chapter": 10,
        "title": "Derived Constructor & Inherited Method Loop (Allowance)",
        "prompt": (
            "Given Wallet(owner) with deposit(amount) and show(), write Allowance(Wallet):\n"
            "__init__(self, owner, weekly) calls Wallet.__init__(self, owner) and stores weekly.\n"
            "pay_weeks(self, weeks) loops weeks times calling self.deposit(self.weekly)."
        ),
        "mode": "harness",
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
        "title": "Extending Base Method (Contractor)",
        "prompt": (
            "Given Employee(name) with log(hours) and show(), write Contractor(Employee):\n"
            "__init__(self, name, rate) calls Employee.__init__(self, name) and stores rate.\n"
            "Override show(self) to call Employee.show(self), then print 'Invoice: $<hours*rate:,.2f>'."
        ),
        "mode": "harness",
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
        "title": "Multi-Level Inheritance (StudentChecking)",
        "prompt": (
            "Given Account -> Checking, write StudentChecking(Checking) with no __init__.\n"
            "Override fee(self): return 0.0 if self.balance >= 500 else Account.fee(self) / 2."
        ),
        "mode": "harness",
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
        "title": "Multiple Inheritance & MRO (ClearanceItem)",
        "prompt": (
            "Derive ClearanceItem(Product, DiscountMixin) with no __init__.\n"
            "Add final_tag(self, percent) returning '<name>: $<sale_price:.2f> after <percent>% off'."
        ),
        "mode": "harness",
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

    # --- CHAPTER 11: Exception Handling, Custom Exceptions, finally ---
    {
        "id": "Ch11-P8",
        "chapter": 11,
        "title": "Catching KeyError & ValueError",
        "prompt": (
            "Given prices = {'tea': 2.25, 'coffee': 2.75, 'cocoa': 3.5}, inside a try block read drink (str)\n"
            "and cups (int), print 'Cost: $<total:.2f>'. Catch KeyError -> 'Not on the menu.'\n"
            "Catch ValueError -> 'Cups must be a whole number.' Always print 'Next customer.' after try."
        ),
        "mode": "stdio",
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
        "title": "finally Block & Read Counter",
        "prompt": (
            "Set read = 0 before try. Inside try, read width (float) -> read += 1, then length (float) -> read += 1,\n"
            "and print 'Area: <w*l:.1f>'. Catch ValueError -> 'Enter numbers only.'\n"
            "In finally, print 'Values read: <read>'."
        ),
        "mode": "stdio",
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
        "title": "Custom Exception with self.value (LowBalanceError)",
        "prompt": (
            "Define LowBalanceError(Exception) with __init__(self, value) setting self.value = value.\n"
            "Inside try, read balance (float) and price (float). If price > balance, raise LowBalanceError(price - balance).\n"
            "Otherwise print 'Balance left: $<bal-price:.2f>'. Catch LowBalanceError as excpt -> 'Short by $<excpt.value:.2f>'.\n"
            "Catch ValueError -> 'Amounts must be numbers.' Always print 'Card returned.' after try."
        ),
        "mode": "stdio",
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
        "title": "try/except Inside a Loop",
        "prompt": (
            "Read a label (str) and a line of space-separated tokens. Loop over split() tokens:\n"
            "inside try, convert with int() and add to total; on ValueError, increment skipped (print nothing).\n"
            "After loop, print:\n"
            "  <label> total: <total>\n"
            "  Skipped: <skipped>"
        ),
        "mode": "stdio",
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


# ==============================================================================
# CODE EXECUTION & GRADING ENGINE
# ==============================================================================
def run_test_case(question, user_code, test):
    """Executes user_code against a single test case and compares exact stdout."""
    if question["mode"] == "harness":
        harness = question["harness"]
        if "{USER_CODE}" in harness:
            full_code = harness.replace("{USER_CODE}", user_code)
        else:
            full_code = f"{user_code}\n\n{harness}"
    else:
        full_code = user_code

    inputs = iter(test["inputs"])

    def fake_input(prompt=""):
        try:
            return next(inputs)
        except StopIteration:
            raise EOFError("Program asked for more inputs than expected.")

    stdout_capture = io.StringIO()
    old_cwd = os.getcwd()

    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            os.chdir(tmpdir)
            for fname, content in test.get("files", {}).items():
                with open(fname, "w", encoding="utf-8") as f:
                    f.write(content)

            env = {"__name__": "__main__"}
            with patch("builtins.input", side_effect=fake_input), redirect_stdout(stdout_capture):
                exec(full_code, env)

        actual = stdout_capture.getvalue().rstrip("\n")
        expected = test["expected"].rstrip("\n")
        return actual == expected, actual, expected
    except Exception as exc:
        return False, f"RUNTIME ERROR: {type(exc).__name__}: {exc}", test["expected"]
    finally:
        os.chdir(old_cwd)


def read_multiline_code():
    """Reads multi-line Python code until the user types 'END' on its own line."""
    print("Type/paste your Python code below. Enter 'END' on a new line to submit (or 'SKIP' / 'HINT'):")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        cmd = line.strip()
        if cmd == "END":
            return "\n".join(lines), None
        if cmd in ("SKIP", "HINT", "QUIT") and not lines:
            return None, cmd
        lines.append(line)
    return "\n".join(lines), None


def run_quiz():
    print("=" * 68)
    print("  COMP 163 — 20-QUESTION CUMULATIVE CODING QUIZ (CHAPTERS 6–11)")
    print("=" * 68)
    print(f"Loaded {len(QUESTION_BANK)} curated prompts (4 per chapter).")
    print("Selecting 20 random prompts for this session...\n")

    quiz_questions = random.sample(QUESTION_BANK, k=20)
    score = 0
    missed = []

    for idx, q in enumerate(quiz_questions, start=1):
        print("-" * 68)
        print(f"Question {idx}/20  |  [{q['id']} - Chapter {q['chapter']}] {q['title']}")
        print("-" * 68)
        print(q["prompt"])
        if q["mode"] == "harness" and "{USER_CODE}" in q["harness"]:
            given_base = q["harness"].split("{USER_CODE}")[0].strip()
            print("\nGiven Base Class(es):\n" + given_base)
        print(f"\nSample Input 1: {q['tests'][0]['inputs']}")
        print(f"Expected Output 1:\n{q['tests'][0]['expected']}\n")

        while True:
            code, action = read_multiline_code()
            if action == "QUIT":
                print(f"\nSession ended early. Score: {score}/{idx - 1}")
                return
            if action == "SKIP":
                print("\n[Skipped] Reference Solution:\n" + q["solution"] + "\n")
                missed.append(q["id"])
                break
            if action == "HINT":
                first_line = q["solution"].splitlines()[0]
                print(f"\n[Hint] Starts with: `{first_line}`\n")
                continue

            all_passed = True
            for t_idx, test in enumerate(q["tests"], start=1):
                passed, actual, expected = run_test_case(q, code, test)
                if not passed:
                    all_passed = False
                    print(f"\n[X] Failed Sample Run {t_idx} (Inputs: {test['inputs']})")
                    print(f"--- Expected ---\n{expected}")
                    print(f"--- Your Output ---\n{actual}\n")

            if all_passed:
                print(f"\n[✓] All {len(q['tests'])} sample runs passed!\n")
                score += 1
                break
            else:
                retry = input("Press Enter to try again, or type 'S' to skip & view solution: ").strip().upper()
                if retry == "S":
                    print("\nReference Solution:\n" + q["solution"] + "\n")
                    missed.append(q["id"])
                    break

    print("=" * 68)
    print(f"  QUIZ COMPLETE! Final Score: {score} / 20 ({score / 20 * 100:.0f}%)")
    if missed:
        print(f"  Review these IDs: {', '.join(missed)}")
    else:
        print("  Flawless run across all 6 chapters!")
    print("=" * 68)


if __name__ == "__main__":
    run_quiz()