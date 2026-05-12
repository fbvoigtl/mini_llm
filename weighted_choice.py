import random


def weighted_choice(weights):
    total = 0
    for key in weights:
        total = total + weights[key]

    r = random.random() * total

    laufende_summe = 0
    for key in weights:
        laufende_summe = laufende_summe + weights[key]
        if r < laufende_summe:
            return key


if __name__ == "__main__":
    d = {"a": 3, "b": 2, " ": 4}
    counts = {"a": 0, "b": 0, " ": 0}
    for i in range(10000):
        gewaehlt = weighted_choice(d)
        counts[gewaehlt] = counts[gewaehlt] + 1
    print(counts)
