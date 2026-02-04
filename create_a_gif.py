# img import (check terminal to confirm proper install): pip3 install imageio
from PIL import Image
import imageio.v3 as iio
import os

# Load all images from a folder
image_paths = [
    "/Users/matthewbarrett/Desktop/Code/Personal/stella-1.png",
    "/Users/matthewbarrett/Desktop/Code/Personal/stella-2.png",
    "/Users/matthewbarrett/Desktop/Code/Personal/stella-3.png"
]
images = []

# Get size from the first image
base_image = Image.open(image_paths[0])
size = base_image.size

# Resize all images to the same size
for path in image_paths:
    img = Image.open(path).convert("RGB")
    img = img.resize(size)
    images.append(img)

# Save as GIF
iio.imwrite('stella_new.gif', images, duration=500, loop=0)

