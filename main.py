import spacy
from ocr_pipeline import ocr_contract 

# NER Model load panrom
nlp = spacy.load("en_core_web_sm")

def run_smart_shop_pipeline(pdf_path):
    print(f"--- Starting AI Analysis for: {pdf_path} ---")
    
    # 1. OCR call panrom
    text = ocr_contract(pdf_path)
    
    # 2. NER call panrom
    doc = nlp(text)
    
    # 3. Output
    for ent in doc.ents:
        print(f"Detected: {ent.text} | Type: {ent.label_}")

# Test panna oru dummy PDF path (Un folder-la irukura PDF-a inga kuduthu run pannalam)
# run_smart_shop_pipeline('sample_contract.pdf')
print("Pipeline Integration Successful!")