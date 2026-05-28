import inflect

def main():
    p = inflect.engine()

    names = []

    while True:
        try:
            name = input("Enter a name (or Ctrl-D to finish): ")
            names.append(name)
        except EOFError:
            break

    if len(names) == 1:
        print(f"Adieu, adieu, to {names[0]}")
    else:
        last_name = names.pop()  
        names_str = ', '.join(names)  
        print(f"Adieu, adieu, to {names_str}, and {last_name}")

if __name__ == "__main__":
    main()