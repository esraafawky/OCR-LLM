from pdf2image import convert_from_path
import numpy as np
def pdf_to_images(pdf_path):
    images = convert_from_path(pdf_path, dpi=300)
    return images

import easyocr

reader = easyocr.Reader(['en'])  

def extract_text_from_image(image):
    image_np = np.array(image)
    results = reader.readtext(image_np, detail=0)
    return results

