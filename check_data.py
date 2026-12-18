"""users.csv-ийн чанарыг шалгана.

Ажиллуулах: python3 check_data.py users.csv
Шалгах зүйлс: мөрийн тоо, хоосон талбар, и-мэйлийн формат,
и-мэйлийн давхардал, насны муж (0 < age < 120).
Мөрийн дугаар: толгой = 1-р мөр, тиймээс эхний өгөгдөл = 2-р мөр.
Асуудал олдвол exit code 1, цэвэр бол 0.
"""
import csv
import re
import sys

EXPECTED_ROWS = 20
FIELDS = ["name", "email", "age", "country", "role"]
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

if len(sys.argv) != 2:
    print("Ашиглах: python3 check_data.py <файл.csv>")
    sys.exit(2)

path = sys.argv[1]
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

problems = []   # олдсон асуудал бүрийг энд нэмнэ
emails = {}     # давхардлыг илрүүлэхэд: email -> [мөрийн дугаарууд]

# 1. Мөрийн тоо
if len(rows) != EXPECTED_ROWS:
    problems.append(f"Мөрийн тоо: {len(rows)} ({EXPECTED_ROWS} байх ёстой)")

for n, row in enumerate(rows, start=2):
    # 2. Хоосон талбар
    for field in FIELDS:
        if not (row.get(field) or "").strip():
            problems.append(f"Мөр {n}: {field} хоосон")

    # 3. И-мэйлийн формат
    email = (row.get("email") or "").strip().lower()
    if email:
        if not EMAIL_RE.match(email):
            problems.append(f'Мөр {n}: "{email}" — и-мэйлийн формат буруу')
        # давхардлыг дараа шалгахын тулд цуглуулна
        emails.setdefault(email, []).append(n)

    # 4. Насны муж
    age_text = (row.get("age") or "").strip()
    if age_text:
        try:
            age = int(age_text)
        except ValueError:
            problems.append(f"Мөр {n}: age={age_text} — тоо биш")
        else:
            if not 0 < age < 120:
                problems.append(f"Мөр {n}: age={age} — мужаас гадуур")

# 5. И-мэйлийн давхардал (бүх мөрийг үзсэний дараа)
for email, line_numbers in emails.items():
    if len(line_numbers) > 1:
        nums = ", ".join(str(x) for x in line_numbers)
        problems.append(f"Мөр {nums}: {email} давхардсан")

for p in problems:
    print(p)
print(f"Нийт асуудал: {len(problems)}" if problems else "Асуудал олдсонгүй")
sys.exit(1 if problems else 0)
