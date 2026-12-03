from datetime import date

import pytest

from seasons import parse_date, minutes_between, minutes_in_words


def test_parse_date_valid():
    assert parse_date("2000-01-01") == date(2000, 1, 1)
    assert parse_date("2024-02-29") == date(2024, 2, 29)


def test_parse_date_bad_format():
    for s in ["", "cat", "January 1, 1999", "1999/01/01", "1999-1-1",
              "99-01-01", " 2000-01-01", "2000-01-01\n"]:
        with pytest.raises(ValueError):
            parse_date(s)


def test_parse_date_impossible():
    for s in ["2023-02-29", "2023-13-01", "2023-00-10", "2023-04-31"]:
        with pytest.raises(ValueError):
            parse_date(s)


def test_minutes_between():
    assert minutes_between(date(2022, 1, 1), date(2023, 1, 1)) == 525600
    assert minutes_between(date(2023, 1, 1), date(2024, 1, 1)) == 525600
    assert minutes_between(date(2024, 1, 1), date(2025, 1, 1)) == 527040  # leap
    assert minutes_between(date(2021, 1, 1), date(2023, 1, 1)) == 1051200
    assert minutes_between(date(2023, 1, 1), date(2025, 1, 1)) == 1052640
    assert minutes_between(date(2025, 5, 5), date(2025, 5, 5)) == 0


def test_minutes_between_future():
    with pytest.raises(ValueError):
        minutes_between(date(2030, 1, 1), date(2029, 12, 31))


def test_minutes_in_words():
    assert (minutes_in_words(date(2022, 1, 1), date(2023, 1, 1))
            == "Five hundred twenty-five thousand, six hundred minutes")
    assert (minutes_in_words(date(2024, 1, 1), date(2025, 1, 1))
            == "Five hundred twenty-seven thousand forty minutes")
    assert (minutes_in_words(date(2021, 1, 1), date(2023, 1, 1))
            == "One million, fifty-one thousand, two hundred minutes")
    assert (minutes_in_words(date(2023, 1, 1), date(2025, 1, 1))
            == "One million, fifty-two thousand, six hundred forty minutes")
    assert minutes_in_words(date(2025, 5, 5), date(2025, 5, 5)) == "Zero minutes"
