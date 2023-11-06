from .nailimage import NailImage
from .thread import Thread
from .nail import init_nails_circle

from PIL import Image
from PIL.ImageOps import invert
import numpy as np

def init_image_array(filename: str, resize) -> np.ndarray[int]:
    image = Image.open(filename).convert('L')
    image = image.resize((image.width * resize, image.height * resize))
    image = invert(image)
    return np.array(image)