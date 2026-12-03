from datetime import date
import re
import sys

import inflect

p = inflect.engine()


def main():
    try:
        birth = parse_date(input("Date of Birth: "))
    except (ValueError, EOFError):
        sys.exit("Invalid date")
    print(minutes_in_words(birth, date.today()))


def parse_date(s):
    """Convert 'YYYY-MM-DD' to a date. Raise ValueError if invalid."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        raise ValueError("Invalid date format")
    year, month, day = (int(part) for part in s.split("-"))
    return date(year, month, day)


def minutes_between(birth, today):
    """Whole minutes from midnight of birth to midnight of today."""
    if birth > today:
        raise ValueError("Date is in the future")
    return round((today - birth).total_seconds() / 60)


def minutes_in_words(birth, today):
    n = minutes_between(birth, today)
    words = p.number_to_words(n, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()