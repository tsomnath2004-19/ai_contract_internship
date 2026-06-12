import json

# Load the file you downloaded
file_path = 'CUAD_v1.json'

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Let's print the number of contracts in the dataset
print(f"Successfully loaded the dataset!")
print(f"Total entries: {len(data['data'])}")

# Show us the title of the first contract to make sure it's working
print(f"First contract title: {data['data'][0]['title']}")