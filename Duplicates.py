def find_duplicate_characters(s):
    # Clean string
    s = s.replace(" ", "").lower()

    # Dictionary to store frequencies
    freq = {}

    for char in s:
        freq[char] = freq.get(char, 0) + 1

    # Display only duplicates
    duplicates = {ch: count for ch, count in freq.items() if count > 1}

    if duplicates:
        print("\n🔍 Duplicate Characters Found:\n")
        for ch, count in duplicates.items():
            print(f"'{ch}' → {count} times")
    else:
        print("\n✅ No duplicate characters found.")


if __name__ == "__main__":
    print("🧩 Duplicate Character Finder 🧩")
    text = input("Enter a string: ")
    find_duplicate_characters(text)
