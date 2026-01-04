import os
import re

DATA_FOLDER = "data"

def build_index():
    index = {}

    for filename in os.listdir(DATA_FOLDER):
        if filename.endswith(".txt"):
            path = os.path.join(DATA_FOLDER, filename)
            with open(path, "r", encoding="utf-8") as file:
                text = file.read().lower()
                words = re.findall(r'\w+', text)

                for word in words:
                    if word not in index:
                        index[word] = {}
                    if filename not in index[word]:
                        index[word][filename] = 0
                    index[word][filename] += 1

    return index


def search(index, query):
    query = query.lower()

    if query in index:
        print(f"\n🔍 Results for '{query}':\n")
        for file, count in index[query].items():
            print(f"📄 {file} → {count} times")
    else:
        print("\n❌ Word not found in any file.")


if __name__ == "__main__":
    search_index = build_index()
    word = input("Enter word to search: ")
    search(search_index, word)
