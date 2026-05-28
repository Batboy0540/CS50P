def main():
    grocery = {}

    while True:
        try:
            item = input().strip()
            if item == "":
                break
            key = item.lower()
            grocery[key] = grocery.get(key, 0) + 1
        except EOFError:
            break

    for item in sorted(grocery):
        print(f"{grocery[item]} {item.upper()}")


if __name__ == "__main__":
    main()
