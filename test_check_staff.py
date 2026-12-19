"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    check_accuracy, check_completeness, check_consistency, check_timeliness,
    check_uniqueness, check_validity, k_anonymity,
)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def reasons(found):
    return [why.split()[0] for _, why in found]


# ---------------------------------------------------------------- Uniqueness (U2)
def test_u2_same_staff_id_for_different_person_is_found():
    rows = rows_of(row(), row(lastname="Сүх", firstname="Дорж"))
    assert [(n, why.split()[0]) for n, why in check_uniqueness(rows)] == [(3, "U2")]


def test_u2_same_person_with_same_id_is_not_u2():
    found = check_uniqueness(rows_of(row(), row(email="other@example.edu")))
    assert "U2" not in reasons(found)


# ---------------------------------------------------------------- Completeness
def test_c1_empty_required_field_is_found():
    found = check_completeness(rows_of(row(email="")))
    assert reasons(found) == ["C1"]


def test_c2_placeholder_values_are_found():
    rows = rows_of(row(ext_phone="0"), row(room="-"), row(room=" "),
                   row(room="мэдээлэл байхгүй"), row(room="мэдээлэл байхгvй"))
    assert [n for n, _ in check_completeness(rows)] == [2, 3, 4, 5, 6]


def test_c_empty_optional_fields_are_not_violations():
    assert check_completeness(rows_of(row(ext_phone="", room=""))) == []


def test_c_clean_row_is_not_flagged():
    assert check_completeness(rows_of(row())) == []


# ---------------------------------------------------------------- Validity
def test_v_bad_formats_are_found():
    bad = [row(email="abc@example"), row(email="a@@example.edu"), row(email="a.example.edu"),
           row(email="a@example.edu."), row(ext_phone="123"), row(room="3210"),
           row(hire_date="2019/03/15"), row(hire_date="2026-13-01"), row(staff_id="S123")]
    assert [n for n, _ in check_validity(rows_of(*bad))] == list(range(2, 11))


def test_v3_multiple_emails_in_one_cell_are_found():
    for cell in ("a@example.edu; b@example.edu", "a@example.edu, b@example.edu",
                 "a@example.edu b@example.edu"):
        assert reasons(check_validity(rows_of(row(email=cell)))) == ["V3"]


def test_v_clean_row_and_valid_room_with_letter_are_not_flagged():
    assert check_validity(rows_of(row(), row(room="321а"))) == []


def test_v_format_is_not_checked_when_value_is_missing():
    # Дутуу утга нь Completeness-ийн асуудал. Validity-д давхар тоолохгүй
    assert check_validity(rows_of(row(email="", room="-", ext_phone="0"))) == []


def test_v7_hire_date_boundary_as_of():
    assert check_validity(rows_of(row(hire_date="2026-09-01"))) == []
    assert reasons(check_validity(rows_of(row(hire_date="2026-09-02")))) == ["V7"]


# ---------------------------------------------------------------- Consistency
def test_s1_latin_lookalike_in_name_is_found():
    # Латин "T", "p", "a" нь кирилл "Т", "р", "а"-тай нүдэнд ижил
    for bad in ("Tэмүүлэн", "Эpдэнэ", "Жaргал"):
        assert reasons(check_consistency(rows_of(row(firstname=bad)))) == ["S1"]


def test_s2_extra_whitespace_in_name_is_found():
    for bad in (" Бат", "Бат ", "Бат  "):
        assert reasons(check_consistency(rows_of(row(lastname=bad)))) == ["S2"]


def test_s_hyphenated_cyrillic_name_is_not_flagged():
    assert check_consistency(rows_of(row(lastname="Бат-Эрдэнэ"))) == []


def test_s4_education_variants_are_found():
    for bad in ("MSc", "Master", "магистр", "Магистр ", "Бакалавр.", "Доктор (Ph.D)"):
        assert reasons(check_consistency(rows_of(row(education=bad)))) == ["S4"]


def test_s3_job_title_outside_list_is_found():
    assert reasons(check_consistency(rows_of(row(job_title="Director")))) == ["S3"]


def test_s_clean_row_is_not_flagged():
    assert check_consistency(rows_of(row())) == []


# ---------------------------------------------------------------- Accuracy
def test_a1_unknown_unit_id_is_found():
    assert reasons(check_accuracy(rows_of(row(unit_id="U99")), UNITS)) == ["A1"]


def test_a2_unit_name_mismatch_is_found():
    found = check_accuracy(rows_of(row(unit_id="U02")), UNITS)  # нэр нь U01-ийнх
    assert reasons(found) == ["A2"]


def test_a_matching_unit_is_not_flagged():
    assert check_accuracy(rows_of(row()), UNITS) == []


# ---------------------------------------------------------------- Timeliness
def test_t1_stale_record_is_found():
    assert reasons(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == ["T1"]


def test_t1_boundary_2024_09_01_is_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


def test_t_recent_record_is_not_flagged():
    assert check_timeliness(rows_of(row(updated_at="2026-03-01"))) == []


# ---------------------------------------------------------------- k-anonymity
def test_k1_unique_combination_is_found():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх"),
                   row(staff_id="S10003", firstname="Дорж", job_title="Профессор"))
    assert k_anonymity(rows) == [4]


def test_k_no_unique_combination_when_all_groups_have_two():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх"))
    assert k_anonymity(rows) == []
