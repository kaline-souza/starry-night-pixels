# Starry Night Pixels

Rearranging the 160,000 pixels of my own photos to rebuild Van Gogh's
*The Starry Night* — with Python lists, a brightness function and
`sorted` with `key`.

[Versão em português](README.pt-BR.md)

## The idea

One photo donates the **colors**, *The Starry Night* donates the
**drawing**. Both images are resized to 400×400, so each side has
exactly 160,000 pixels. My photo's pixels are sorted by brightness
and placed, darkest to brightest, into the darkest-to-brightest spots
of *The Starry Night*.

No pixel is invented and none is lost: the result is made of exactly
the same 160,000 pixels as the original photo, only rearranged.

## Results

### Cactus (Sítio Novo, Brazil)

| Original photo | Rearranged as The Starry Night |
|---|---|
| ![Cactus under a deep blue sky](images/cactus.jpg) | ![The Starry Night in cactus colors](images/cactus-starry-night.png) |

### Cactus (São Paulo do Potengi, Brazil)

| Original photo | Rearranged as The Starry Night |
|---|---|
| ![Green cacti in a field](images/cactus-2.jpg) | ![The Starry Night in green tones](images/cactus-2-starry-night.png) |

### Beach (Pirangi do Sul, Brazil)

| Original photo | Rearranged as The Starry Night |
|---|---|
| ![Beach at sunset](images/beach.jpg) | ![The Starry Night in sunset colors](images/beach-starry-night.png) |

The donor photo sets the mood: the beach produced a golden, warm
version; the cactus under a deep blue sky produced a blue, nocturnal
one — closest to Van Gogh's original.

## The mathematics of this project

- **Brightness as an average.** Each pixel is a tuple
  `(red, green, blue)` with values from 0 to 255. Its brightness is
  the arithmetic mean of the three channels:
  `brightness = (R + G + B) / 3`. A black pixel `(0, 0, 0)` has
  brightness 0; a white pixel `(255, 255, 255)` has brightness 255.
- **Sorting by a key.** `sorted(pixels, key=brightness)` orders the
  list using a function as the comparison rule — the same idea as
  ordering numbers, applied to pixels through their brightness.
- **A bijection between two sets of 160,000 elements.** Sorting both
  sides by the same criterion pairs the *k*-th darkest pixel of my
  photo with the *k*-th darkest spot of *The Starry Night*, for every
  *k* from 1 to 160,000. That one-to-one correspondence is why the
  drawing survives intact while the palette changes completely.

## How to run

```bash
pip install pillow requests
python starry_night_pixels.py images/cactus.jpg
```

The script downloads *The Starry Night* from Wikimedia Commons
(public domain), rearranges your photo's pixels and saves the result
next to the original photo. Try it with any colorful photo: the more
varied the colors and brightness, the richer the result.

## What I practiced

Lists, tuples, `len()`, indexes `[0]` and `[-1]`, functions and
arithmetic — plus one new piece, `sorted` with `key`, the heart of
the project.
