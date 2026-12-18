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