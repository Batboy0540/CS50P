import sys
from PIL import Image, ImageOps

# Check command-line arguments
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file = sys.argv[1]
output_file = sys.argv[2]

# Check file extensions
valid_extensions = [".jpg", ".jpeg", ".png"]

def get_extension(filename):
    return filename.lower().split(".")[-1]

input_ext = "." + get_extension(input_file)
output_ext = "." + get_extension(output_file)

if input_ext not in valid_extensions or output_ext not in valid_extensions:
    sys.exit("Invalid output")

if input_ext != output_ext:
    sys.exit("Input and output have different extensions")

# Try opening input image
try:
    with Image.open(input_file) as img:
        # Open shirt image
        shirt = Image.open("shirt.png")

        # Resize and crop input image to match shirt size
        img = ImageOps.fit(img, shirt.size)

        # Overlay shirt
        img.paste(shirt, shirt)

        # Save result
        img.save(output_file)

except FileNotFoundError:
    sys.exit("Input does not exist")