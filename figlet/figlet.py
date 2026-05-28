import sys
import random
from pyfiglet import Figlet

def main():
    figlet = Figlet()

    if len(sys.argv) == 1:
    
        font = random.choice(figlet.getFonts())
        figlet.setFont(font=font)
    elif len(sys.argv) == 3:
        if sys.argv[1] not in ["-f", "--font"]:
            print("Invalid usage")
            sys.exit(1)
        font = sys.argv[2]
        if font not in figlet.getFonts():
            print("Invalid usage")
            sys.exit(1)
        figlet.setFont(font=font)
    else:
        print("Invalid usage")
        sys.exit(1)

    text = input("Enter text: ")

    print(figlet.renderText(text))

if __name__ == "__main__":
    main()