import json

# 1. Open the file
with open('CUAD_v1.json', 'r', encoding='utf-8') as f:
    raw_data = json.load(f)

# 2. Create a clean list
clean_data = []

# 3. Loop panni ovvoru contract-a eduthu process panrom
for contract in raw_data['data']:
    # Contract title and text-a matum separate panrom
    processed_contract = {
        'title': contract['title'],
        'context': contract['paragraphs'][0]['context'] # First paragraph text
    }
    clean_data.append(processed_contract)

# 4. Clean-ana data-va puthu file-la save panrom
with open('clean_cuad.json', 'w', encoding='utf-8') as f:
    json.dump(clean_data, f, indent=4)

print("Data processing complete! Check clean_cuad.json file.")