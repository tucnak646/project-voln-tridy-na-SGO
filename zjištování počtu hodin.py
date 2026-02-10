from pdf2image import convert_from_path
import cv2
import numpy as np


def pdf_to_images(pdf_path, dpi=300, i=int):
    """Convert a PDF file to a list of images."""
    image = convert_from_path(pdf_path, dpi=dpi)[i]
    return image

def image_to_black_and_white(image):
    """Convert an image to black and white."""
    gray_image = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
    bw = cv2.adaptiveThreshold(
    ~gray_image, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY, 15, -2
    )
    return bw

def extract_vertical_lines(bw, img):
    """Extract vertical lines from a black and white image."""
    vertical = bw.copy()
    vertical_size = img.shape[1] // 5
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, vertical_size))
    vertical = cv2.erode(vertical, kernel)
    vertical = cv2.dilate(vertical, kernel)
    return vertical

def extract_horizontal_lines(bw, img):
    """Extract horizontal lines from a black and white image."""
    horizontal = bw.copy()
    horizontal_size = img.shape[0] // 2
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (horizontal_size, 1))
    horizontal = cv2.erode(horizontal, kernel)
    horizontal = cv2.dilate(horizontal, kernel)
    return horizontal

img = pdf_to_images("./rozvtrid.pdf", dpi=300, i=0)
image = image_to_black_and_white(img)
vertical = extract_vertical_lines(image, np.array(img))
horizontal = extract_horizontal_lines(image, np.array(img))

def zjištění_počtu_čar(horizontal, vertical):
    
    contours1, _ = cv2.findContours(vertical, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # kolik kontur je, tolik je čar
    num_lines = len(contours1)
    print("Počet vertikálních čar:", num_lines)

    contours2, _ = cv2.findContours(horizontal, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    num_lines_horizontal = len(contours2)
    print("Počet horizontálních čar:", num_lines_horizontal)


def odělění_okrajů(vertical, horizontal):
    """Remove the outer borders from the vertical and horizontal lines."""

    contours_v, _ = cv2.findContours(
        vertical,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    contours_h, _ = cv2.findContours(
        horizontal,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # vertikální – podle X
    contours_v = sorted(contours_v, key=lambda c: cv2.boundingRect(c)[0])

    # horizontální – podle Y
    contours_h = sorted(contours_h, key=lambda c: cv2.boundingRect(c)[1])

    contours_v = contours_v[1:-1]
    contours_h = contours_h[1:-1]

    vertical_clean = np.zeros_like(vertical)
    horizontal_clean = np.zeros_like(horizontal)

    cv2.drawContours(vertical_clean, contours_v, -1, 255, cv2.FILLED)
    cv2.drawContours(horizontal_clean, contours_h, -1, 255, cv2.FILLED)
    return vertical_clean, horizontal_clean

vertical_clean, horizontal_clean = odělění_okrajů(vertical, horizontal)

zjištění_počtu_čar(horizontal_clean, vertical_clean)
