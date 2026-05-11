import json

def save_results(players):

    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(players, file, indent=4, ensure_ascii=False)

def load_results():

    try:

        with open("results.json", "r") as file:

            content = file.read().strip()

            if not content:
                return []

            return json.loads(content)

    except FileNotFoundError:
        return []
