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
        i = 0
        while i < len(word):
            # Stop if we hit a normal vowel
            if word[i] in vowels:
                break
            # Stop if 'y' is acting as a vowel (not the very first letter)
            if word[i] == "y" and i > 0:
                break
            # If we hit 'qu', skip both letters together
            if word[i:i+2] == "qu":
                i += 2
                break
            i += 1

        new_text.append(word[i:] + word[:i] + "ay")

    return " ".join(new_text)

    


