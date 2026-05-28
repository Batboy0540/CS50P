from datetime import date
import sys
import inflect


class Person:
    def __init__(self, birthdate_str):
        self._birthdate = self.parse_date(birthdate_str)

    def __str__(self):
        return f"Birthdate: {self._birthdate}"

    @staticmethod
    def parse_date(s):
        try:
            year, month, day = s.strip().split("-")
            return date(int(year), int(month), int(day))
        except Exception:
            raise ValueError("Invalid date")

    @property
    def birthdate(self):
        return self._birthdate

    def minutes_lived(self):
        today = date.today()
        delta = today - self._birthdate
        return delta.days * 24 * 60


class Formatter:
    def __init__(self):
        self.p = inflect.engine()

    def format_minutes(self, minutes):
        words = self.p.number_to_words(minutes, andword="")
        return words.capitalize() + " minutes"


def main():
    try:
        s = input("Date of Birth: ")
        person = Person(s)

        minutes = person.minutes_lived()

        formatter = Formatter()
        result = formatter.format_minutes(minutes)

        print(result)

    except ValueError:
        sys.exit("Invalid date")


if __name__ == "__main__":
    main()