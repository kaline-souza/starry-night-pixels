"""Rearrange the pixels of one of my photos to rebuild The Starry Night.

One photo donates the colors, The Starry Night donates the drawing.
Both images are resized to 400x400, so each side has exactly
160,000 pixels. The pixels of my photo are sorted by brightness and
placed, darkest to brightest, into the darkest-to-brightest spots of
The Starry Night. No pixel is invented: the result uses exactly the
same 160,000 pixels as the original photo, only rearranged.

Usage:
    python starry_night_pixels.py images/cactus.jpg
"""

import sys
from io import BytesIO

import requests
from PIL import Image

# Address of The Starry Night on the internet (Wikimedia, public domain)
STARRY_NIGHT_URL = (
    "https://commons.wikimedia.org/wiki/Special:FilePath/"
    "VanGogh-starry_night.jpg?width=500"
)

# "Badge" so the site accepts the download (without it, it refuses)
HEADER = {"User-Agent": "Mozilla/5.0"}


def brightness(pixel):
    """Measure a pixel's brightness: the average of red, green and blue.

    Dark pixel = brightness near 0. Bright pixel = brightness near 255.
    """
    return sum(pixel) / 3


def main():
    # The photo that donates the colors comes from the command line
    photo_path = sys.argv[1] if len(sys.argv) > 1 else "images/cactus.jpg"

    # Open my photo and set it to 400x400 (160,000 pixels)
    photo = Image.open(photo_path).convert("RGB").resize((400, 400))

    # Download The Starry Night and set it to the same size
    night = Image.open(
        BytesIO(requests.get(STARRY_NIGHT_URL, headers=HEADER).content)
    ).convert("RGB").resize((400, 400))

    # Turn each image into a list of pixels.
    # Each pixel is a tuple with 3 numbers: (red, green, blue), 0 to 255.
    photo_pixels = list(photo.getdata())
    night_pixels = list(night.getdata())

    # Sort my photo's pixels by brightness, darkest to brightest.
    # key=brightness gives the sorting rule: "sort by each pixel's brightness".
    photo_pixels_sorted = sorted(photo_pixels, key=brightness)

    # Create the list of Starry Night positions: 0, 1, 2, ... up to 159,999.
    # Each position is a "spot" in the image (row by row, left to right).
    positions = list(range(len(night_pixels)))

    # Sort the positions by the brightness of the pixel in each one.
    # lambda position: ... is a quick little function that says:
    # "to sort, look at the brightness of the Starry Night pixel here".
    sorted_positions = sorted(
        positions, key=lambda position: brightness(night_pixels[position])
    )

    # Create the new image list, starting empty (only reserved spots)
    result = [None] * len(night_pixels)

    # zip pairs the two lists together:
    # (darkest Starry Night spot, darkest photo pixel),
    # (second darkest spot, second darkest pixel), and so on.
    for position, pixel in zip(sorted_positions, photo_pixels_sorted):
        # Put the photo pixel in the right spot of the new image
        result[position] = pixel

    # Create the new image and fill it with the rearranged pixels
    new_image = Image.new("RGB", (400, 400))
    new_image.putdata(result)

    # Save the result next to the original photo
    output_path = photo_path.rsplit(".", 1)[0] + "-starry-night.png"
    new_image.save(output_path)
    print(f"Saved {output_path} with {len(result)} rearranged pixels")


if __name__ == "__main__":
    main()
