"""Functions translating text from English to Pig Latin."""


def translate(text):
    """Return translated text into pig latin."""
    vowels = {"a", "e", "i", "o", "u"}
    new_text = []

    for word in text.split():
        # Rule 1: Starts with a vowel, 'xr', or 'yt'
        if word[0] in vowels or word[:2] in {"xr", "yt"}:
            new_text.append(word + "ay")
            continue

        # Rule 2: Find where the consonant cluster ends
        index = 0
        while index < len(word):
            # Stop if we hit a normal vowel
            if word[index] in vowels:
                break
            # Stop if 'y' is acting as a vowel (not the very first letter)
            if word[index] == "y" and index > 0:
                break
            # If we hit 'qu', skip both letters together
            if word[index:index + 2] == "qu":
                index += 2
                break
            index += 1

        new_text.append(word[index:] + word[:index] + "ay")

    return " ".join(new_text)
