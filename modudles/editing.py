import cv2
import numpy as np
from PIL import Image, ImageEnhance

class EditingModule:

    @staticmethod
    def adjust(image, brightness, contrast, sharpness, grayscale):
        if grayscale:
            image = image.convert("L").convert("RGB")

        image = ImageEnhance.Brightness(image).enhance(brightness)
        image = ImageEnhance.Contrast(image).enhance(contrast)
        image = ImageEnhance.Sharpness(image).enhance(sharpness)

        return image

    @staticmethod
    def edges(image):
        arr = np.array(image)
        edges = cv2.Canny(arr, 100, 200)
        return Image.fromarray(edges).convert("RGB")
