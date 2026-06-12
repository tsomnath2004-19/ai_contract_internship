import pytesseract
from pdf2image import convert_from_path

# 1. Path to Tesseract (Un system-la install panna path-a kudunga)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def ocr_contract(pdf_path):
    # 2. PDF-a images-a mathrom
    images = convert_from_path(pdf_path)
    
    full_text = ""
    # 3. Ovvoru image-layum irukura text-a read panrom
    for img in images:
        text = pytesseract.image_to_string(img)
        full_text += text
        
    return full_text

# Example test
print("OCR Pipeline ready!")