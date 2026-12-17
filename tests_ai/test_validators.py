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