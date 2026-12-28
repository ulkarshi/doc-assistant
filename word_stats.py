def average_words(texts):
    total = 0
    if not texts:
        return 0
    for text in texts:
        total += len(text.split())
    return total / len(texts)


if __name__ == "__main__":

    print(average_words(["one two three", "four five"]))
    print(average_words([]))