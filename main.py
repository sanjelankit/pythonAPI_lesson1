import requests

# Ask user for input
character_name = input("Enter character name: ").lower()

# API call
url = "https://api.api-onepiece.com/v2/characters/en"

response = requests.get(url)
data = response.json()

found = False

for character in data:

    if character["name"].lower() == character_name:

        print("\n========= CHARACTER INFO ========")
        print(f"Name  : {character.get('name', 'Unknown')}")
        print(f"Age   : {character.get('age', 'Unknown')}")
        print(f"Fruit : {character.get('fruit', 'None')}")
        print(f"Job   : {character.get('job', 'Unknown')}")
        print(f"Bounty: {character.get('bounty', 'Unknown')}")
        print("==========================")

        found = True
        break


if not found:
    print("Character not found.")