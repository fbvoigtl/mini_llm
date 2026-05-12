def follow_counts(prefix, path="input.txt"):
    alphabet = "abcdefghijklmnopqrstuvwxyz "

    counts = {}
    for ch in alphabet:
        counts[ch] = 0

    datei = open(path, "r", encoding="utf-8")
    text = datei.read()
    datei.close()
    text = text.lower()

    n = len(prefix)
    i = 0
    while i < len(text) - n:
        if text[i:i + n] == prefix:
            next_ch = text[i + n]
            if next_ch in counts:
                counts[next_ch] = counts[next_ch] + 1
        i = i + 1

    return counts


if __name__ == "__main__":
    print(follow_counts("da"))
