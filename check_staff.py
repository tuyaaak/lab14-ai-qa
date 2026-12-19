#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)
# updated_at энэ огнооноос өмнө бол хуучирсан (as-of-оос 2 жилийн өмнө)
STALE_BEFORE = date(AS_OF.year - 2, AS_OF.month, AS_OF.day)

REQUIRED = ["staff_id", "lastname", "firstname", "unit_id", "unit_name",
            "job_title", "education", "email", "hire_date", "updated_at"]
OPTIONAL = ["ext_phone", "room"]
JOB_TITLES = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
              "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
              "Инженер", "Менежер"}
EDUCATIONS = {"Бакалавр", "Магистр", "Доктор"}

CYR = "А-ЯЁӨҮа-яёөү"
NAME_RE = re.compile(rf"^[{CYR}]+(-[{CYR}]+)*$")
EMAIL_RE = re.compile(r"^[^@\s,;]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")
STAFF_ID_RE = re.compile(r"^S[0-9]{5}$")
PHONE_RE = re.compile(r"^[0-9]{4}$")
ROOM_RE = re.compile(r"^[0-9]{3}[а-яёөү]?$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
# "мэдээлэл байхгүй" заримдаа буруу үсгээр бичигдсэн (жишээ нь латин "v") тул
# зөвхөн эхний хэсгээр нь таних
PLACEHOLDER_RE = re.compile(r"^(-|0|мэдээлэл\s+байх.*)$", re.IGNORECASE)


def is_placeholder(value):
    """Хоосон, зөвхөн зай, '-', '0', 'мэдээлэл байхгүй' нь утгагүй (орлуулагч) утга."""
    v = (value or "").strip()
    return v == "" or PLACEHOLDER_RE.match(v) is not None


def present(value):
    """Бодит утга байгаа эсэх. Validity/Consistency шалгалтыг зөвхөн ийм үед хийнэ."""
    return not is_placeholder(value)


def parse_date(value):
    """YYYY-MM-DD хэлбэртэй, бодитоор оршин буй огноо бол date, үгүй бол None."""
    v = (value or "").strip()
    if not DATE_RE.match(v):
        return None
    try:
        return date.fromisoformat(v)
    except ValueError:
        return None


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1 яг ижил мөр, U2 нэг staff_id өөр овог/нэртэй хүнд олгогдсон. Хоёуланд нь доод мөр нь зөрчил."""
    found = []
    seen = set()
    owner = {}  # staff_id -> анх олгогдсон хүн (овог, нэр)
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)

        person = (r["lastname"].strip(), r["firstname"].strip())
        sid = r["staff_id"]
        if sid in owner:
            if owner[sid] != person:
                found.append((n, f"U2 {sid} өөр хүнд давхар олгогдсон"))
        else:
            owner[sid] = person
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    """C1 заавал талбар хоосон. C2 орлуулагч утга ('-', '0', 'мэдээлэл байхгүй', зөвхөн зай)."""
    found = []
    for n, r in rows:
        for field in REQUIRED + OPTIONAL:
            v = r.get(field) or ""
            if v == "":
                if field in REQUIRED:
                    found.append((n, f"C1 {field} хоосон"))
            elif is_placeholder(v):
                found.append((n, f"C2 {field}: орлуулагч утга {v!r}"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    """V1-V7: формат ба муж. Зөвхөн утга байгаа үед шалгана."""
    found = []
    for n, r in rows:
        if present(r["staff_id"]) and not STAFF_ID_RE.match(r["staff_id"]):
            found.append((n, f"V1 staff_id формат буруу {r['staff_id']!r}"))

        email = r["email"].strip()
        if present(email):
            parts = [p for p in re.split(r"[;,\s]+", email) if p]
            if len(parts) > 1 and all("@" in p for p in parts):
                found.append((n, "V3 нэг нүдэнд олон email"))
            elif not EMAIL_RE.match(email):
                found.append((n, f"V2 email формат буруу {email!r}"))

        if present(r["ext_phone"]) and not PHONE_RE.match(r["ext_phone"].strip()):
            found.append((n, f"V4 ext_phone формат буруу {r['ext_phone']!r}"))
        if present(r["room"]) and not ROOM_RE.match(r["room"].strip()):
            found.append((n, f"V5 room формат буруу {r['room']!r}"))

        for field in ("hire_date", "updated_at"):
            if present(r[field]) and parse_date(r[field]) is None:
                found.append((n, f"V6 {field} огнооны формат/утга буруу {r[field]!r}"))
        hired = parse_date(r["hire_date"])
        if hired is not None and hired > AS_OF:
            found.append((n, f"V7 hire_date as-of ({AS_OF})-оос хойш {r['hire_date']}"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    """S1 нэрэнд кирилл бус тэмдэгт, S2 нэрэнд илүү зай, S3/S4 хяналттай жагсаалтаас гадуур утга."""
    found = []
    for n, r in rows:
        for field in ("lastname", "firstname"):
            v = r[field]
            if not present(v):
                continue
            if v != v.strip() or re.search(r"\s", v.strip()):
                found.append((n, f"S2 {field}-д илүү зай {v!r}"))
            compact = re.sub(r"\s+", "", v)
            if not NAME_RE.match(compact):
                found.append((n, f"S1 {field}-д кирилл бус тэмдэгт {v!r}"))
        if present(r["job_title"]) and r["job_title"] not in JOB_TITLES:
            found.append((n, f"S3 job_title жагсаалтаас гадуур {r['job_title']!r}"))
        if present(r["education"]) and r["education"] not in EDUCATIONS:
            found.append((n, f"S4 education жагсаалтаас гадуур {r['education']!r}"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    """A1 unit_id лавлахад байхгүй, A2 unit_name лавлахын нэртэй яг таарахгүй."""
    found = []
    for n, r in rows:
        uid = r["unit_id"]
        if not present(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id {uid!r} units.csv-д байхгүй"))
        elif present(r["unit_name"]) and r["unit_name"] != units[uid]:
            found.append((n, f"A2 {uid} нь {units[uid]!r} байх ёстой, {r['unit_name']!r} байна"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    """T1 updated_at нь STALE_BEFORE-оос өмнө (2 жилээс илүү шинэчлэгдээгүй)."""
    found = []
    for n, r in rows:
        d = parse_date(r["updated_at"])
        if d is not None and d < STALE_BEFORE:
            found.append((n, f"T1 updated_at хуучирсан {r['updated_at']}"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    counts = Counter(tuple(r[c] for c in qi) for _, r in rows)
    return [n for n, r in rows if counts[tuple(r[c] for c in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
