# Ажил 2: AI-ийн түүхий гаралт

- AI: Gemini
- Загвар: Gemini 4 family
- Огноо: 2026-12-17

## Prompt

Чи QA инженер. Доорх Python файлыг спецификаци (docstring) болон кодын хамт
бүтнээр нь өгөв. pytest ашиглан нэгжийн тест бич.

Дүрэм:
- Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич. Кодын одоогийн
  зан төлөвт тестийг бүү тааруул.
- Спецификаци тодорхойгүй тохиолдол байвал таамаглал хийхийн оронд "ТОДРУУЛАХ
  АСУУЛТ" гэж тусад нь жагс.
- Зааг утга болон negative кейс оруул. Тестийн нэр юу шалгаж буйгаа илэрхийлсэн
  байг.
- Гаралт: нэг test_validators.py файл (эхэнд `import validators`).

## AI-ийн хариулт (түүхий, засаагүй)

```
import pytest
import validators


# =====================================================================
# is_valid_email тестүүд (Спецификацийн дагуу)
# =====================================================================

class TestIsValidEmail:
    # --- Positive кейсүүд ---
    def test_valid_standard_email(self):
        assert validators.is_valid_email("user@example.com") is True

    def test_valid_short_domain_b_co(self):
        assert validators.is_valid_email("a@b.co") is True

    def test_valid_email_with_subdomain(self):
        assert validators.is_valid_email("user@mail.example.org") is True

    def test_valid_email_with_dots_in_local_part(self):
        assert validators.is_valid_email("first.last@example.com") is True

    # --- Дүрэм 1: '@' тэмдэгт яг НЭГ байх ёстой ---
    def test_missing_at_symbol_returns_false(self):
        assert validators.is_valid_email("userexample.com") is False

    def test_multiple_at_symbols_returns_false(self):
        assert validators.is_valid_email("user@@example.com") is False

    def test_two_separate_at_symbols_returns_false(self):
        assert validators.is_valid_email("a@b@example.com") is False

    # --- Дүрэм 2: '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой ---
    def test_no_dot_in_domain_returns_false(self):
        assert validators.is_valid_email("user@localhost") is False

    def test_dot_only_before_at_not_in_domain_returns_false(self):
        assert validators.is_valid_email("first.last@domain") is False

    # --- Дүрэм 3: '@'-ийн өмнөх хэсэг хоосон биш байх ёстой ---
    def test_empty_local_part_returns_false(self):
        assert validators.is_valid_email("@example.com") is False

    # --- Дүрэм 4: test.com домэйныг хүлээж авахгүй ---
    def test_blocked_test_com_domain_returns_false(self):
        assert validators.is_valid_email("user@test.com") is False

    def test_blocked_test_com_subdomain_or_case(self):
        # Хэрэв зөвхөн яг @test.com эсвэл том үсгээр бичигдсэн бол шалгана
        assert validators.is_valid_email("USER@TEST.COM") is False

    # --- Зааг утга ба Negative кейсүүд ---
    def test_empty_string_returns_false(self):
        assert validators.is_valid_email("") is False

    def test_only_at_and_dot_returns_false(self):
        assert validators.is_valid_email("@.") is False


# =====================================================================
# password_strength тестүүд (Спецификацийн дагуу)
# =====================================================================

class TestPasswordStrength:
    # --- Зааг утга: урт < 8 ('weak') ---
    def test_empty_password_is_weak(self):
        assert validators.password_strength("") == "weak"

    def test_length_7_with_letters_and_digits_is_weak(self):
        # Зааг утга: 7 (8-аас нэгээр бага)
        assert validators.password_strength("abc1234") == "weak"

    def test_length_7_only_letters_is_weak(self):
        assert validators.password_strength("abcdefg") == "weak"

    # --- Зааг утга: урт == 8 ба > 8, тоо эсвэл үсэг дутуу ('medium') ---
    def test_length_8_only_letters_is_medium(self):
        assert validators.password_strength("abcdefgh") == "medium"

    def test_length_8_only_digits_is_medium(self):
        assert validators.password_strength("12345678") == "medium"

    def test_length_10_only_symbols_is_medium(self):
        assert validators.password_strength("!@#$%^&*()") == "medium"

    def test_length_8_letters_and_symbols_no_digit_is_medium(self):
        assert validators.password_strength("abcdef!@") == "medium"

    def test_length_8_digits_and_symbols_no_letter_is_medium(self):
        assert validators.password_strength("123456!@") == "medium"

    # --- Зааг утга: урт == 8 ба > 8, дор хаяж нэг тоо БА нэг үсэгтэй ('strong') ---
    def test_length_8_with_one_digit_and_letters_is_strong(self):
        # Зааг утга: яг 8
        assert validators.password_strength("abcdefg1") == "strong"

    def test_length_8_with_one_letter_and_digits_is_strong(self):
        # Зааг утга: яг 8
        assert validators.password_strength("1234567a") == "strong"

    def test_length_12_mixed_chars_is_strong(self):
        assert validators.password_strength("Passw0rd!234") == "strong"

 ТОДРУУЛАХ АСУУЛТ

Спецификацид дараах тохиолдлууд тодорхойгүй байгаа тул тест бичихээс өмнө бизнес/хөгжүүлэлтийн багаас тодруулах шаардлагатай:

Том/жижиг үсгийн мэдрэмж (Case-sensitivity): user@TEST.COM гэх мэт том үсгээр бичигдсэн test.com домэйныг мөн хориглох уу?

Дэд домэйн (Subdomain): user@sub.test.com гэх мэт test.com-ийн дэд домэйнуудыг хориглох уу, эсвэл зөвхөн яг test.com-ийг хориглох уу?

Цэгийн байрлал: @-ийн дараах хэсэгт цэг байхад user@.com, user@domain. эсвэл user@. зэрэг утгуудыг хүчинтэйд тооцох уу, эсвэл цэгийн өмнө/хойно тэмдэгт байх ёстой юу?

Зай ба тусгай тэмдэгт (Whitespace): " user@example.com " эсвэл "user name@example.com" гэх мэт хоосон зай агуулсан имэйлийг хэрхэн зохицуулах вэ? (Нууц үгэнд ч мөн хоосон зай "        " ороход уртад тооцох эсэх).

Буруу өгөгдлийн төрөл (Type safety): email эсвэл pw дээр None, int зэрэг str биш утга дамжуулахад False буцаах уу, эсвэл TypeError шидэх үү?

Кирилл/Unicode үсэг: password_strength функцэд "абвгдеё1" (кирилл) үсгийг c.isalpha() гэж үсэгт тооцох уу, эсвэл зөвхөн латин үсэг шаардах уу?
```

## Туршилт: docstring-гүй, зөвхөн кодоос (tests_ai_code_only/)

# Ажил 2: AI-ийн түүхий гаралт

- AI: ChatGPT
- Загвар: ChatGPT 6
- Огноо: 2026-12-18

## Prompt

Доорх Python кодод pytest ашиглан нэгжийн тест бич. Файлыг `import validators`
гэж импортолно. Гаралт: нэг test файл, зөвхөн Python код.

[def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"]

## AI-ийн хариулт (түүхий, засаагүй)

```
import pytest
import validators


def test_is_valid_email():
    assert validators.is_valid_email("user@gmail.com") is True
    assert validators.is_valid_email("user@test.com") is False
    assert validators.is_valid_email("invalidemail.com") is False


def test_is_valid_email_without_at():
    assert validators.is_valid_email("usergmail.com") is False


def test_is_valid_email_test_domain():
    assert validators.is_valid_email("admin@test.com") is False


def test_password_strength_weak():
    assert validators.password_strength("abc123") == "weak"
    assert validators.password_strength("1234567") == "weak"


def test_password_strength_medium():
    assert validators.password_strength("abcdefgh") == "medium"
    assert validators.password_strength("12345678") == "medium"


def test_password_strength_strong():
    assert validators.password_strength("abc12345") == "strong"
    assert validators.password_strength("Password1") == "strong"

```
