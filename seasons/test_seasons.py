from seasons import Person, Formatter
from datetime import date
import pytest

def test_parse_date_valid():
    d = Person.parse_date("2000-01-01")
    assert d == date(2000, 1, 1)

    def test_parse_date_invalid():
        with pytest.raises(ValueError):
            Person.parse_date("invalid-date")

def test_minutes_lived_today():
    today = date.today()
    p = Person(today.strftime("%Y-%m-%d"))
    assert p.minutes_lived() == 0

def test_minutes_lived_one_day():
    today = date.today()
    yesterday = date(today.year, today.month, today.day - 1)
    p = Person(yesterday.strftime("%Y-%m-%d"))
    assert p.minutes_lived() == 1440 

def test_format_minutes():
    f = Formatter()
    result = f.format_minutes(525600)
    assert "minutes" in result
    assert result[0].isupper()

def test_format_exact():
    f = Formatter()
    assert f.format_minutes(60) == "Sixty minutes"