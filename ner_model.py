import spacy

# Load English NER model
nlp = spacy.load("en_core_web_sm")

# Sample contract text
text = "Zaalima Development Pvt Ltd agrees to pay 50000 INR to the vendor on 15th June 2026."

# Process text
doc = nlp(text)

# Extract entities
for ent in doc.ents:
    print(f"Entity: {ent.text}, Label: {ent.label_}")