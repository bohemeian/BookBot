words = ["cat", "dog", "cat"]
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1