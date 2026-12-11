def count_word(path):
    # Dictionary that maps each word to how many times it appears
    counts  = {}
    # Open the file for reading; "with" closes it automatically afterward
    with open(path, "r", encoding="utf-8") as f:
        # Read the whole file into one string and make it lowercase
        text = f.read().lower()
    # Split on whitespace to get a list of raw words
    for word in text.split():
        # Remove punctuation stuck to the edges of the word
        word = word.strip(".,!?;:\"'")
        # Skip empty strings left over after stripping
        if word == "":
            continue
        # get() returns 0 if the word is new, so +1 is always safe
        counts[word] = counts.get(word, 0) + 1
    return counts


def get_count(pair):
    # pair looks like ("cat", 3); return the number so sorted() can use it
    return pair[1]


def top_words(counts, n):
    # items() gives a list of (word, count) pairs
    # key tells sorted() what to compare; reverse=True means biggest first
    ranked = sorted(counts.items(), key=get_count, reverse=True)
    # Keep only the first n pairs
    return ranked[:n]


if __name__ == "__main__":
    # Count the words in our test file
    counts = count_word("words.txt")
    # Print the 5 most common words with their counts
    for word, count in top_words(counts, 5):
        print(f"{word}: {count}")