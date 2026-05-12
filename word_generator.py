from follow_counts import follow_counts
from weighted_choice import weighted_choice


def generate(n, start, laenge=200):
    text = start.lower()

    i = 0
    while i < laenge:
        prefix = text[len(text) - n:]
        counts = follow_counts(prefix)

        total = 0
        for key in counts:
            total = total + counts[key]

        if total == 0:
            break

        next_ch = weighted_choice(counts)
        text = text + next_ch
        i = i + 1

    return text


if __name__ == "__main__":
    print(generate(2, "da", 200))
