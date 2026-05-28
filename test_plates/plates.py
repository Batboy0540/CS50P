def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # 1. Pituus 2–6
    if len(s) < 2 or len(s) > 6:
        return False

    # 2. Ensimmäiset kaksi merkkiä kirjain
    if not s[0].isalpha() or not s[1].isalpha():
        return False

    # 3. Kaikki alfanumeerisia
    if not s.isalnum():
        return False

    # 4. Numerot eivät voi alkaa nollalla ja kirjainten jälkeen ei voi olla numeroita
    number_started = False

    for char in s:
        if char.isdigit():
            if not number_started:
                if char == "0":
                    return False
                number_started = True
        else:
            if number_started:
                return False

    return True


if __name__ == "__main__":
    main()