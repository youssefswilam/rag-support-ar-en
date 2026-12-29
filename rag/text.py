"""Arabic and English text normalisation for keyword search."""
import re

DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u0640]")
LETTERS = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"})
PREFIXES = ("وال", "بال", "لل", "ال")
STOPWORDS = set(
    "a an the is are do does i my me you it to of in on for can how what when if and or "
    "في من على عن هل ما متى كم هو هي انا او و يمكن".split()
)


def normalise(text: str) -> str:
    return DIACRITICS.sub("", text.lower()).translate(LETTERS)


def tokenize(text: str) -> list[str]:
    tokens = []
    for word in re.findall(r"\w+", normalise(text)):
        if word in STOPWORDS:
            continue
        for prefix in PREFIXES:
            if word.startswith(prefix) and len(word) - len(prefix) >= 3:
                word = word[len(prefix):]
                break
        tokens.append(word)
    return tokens
