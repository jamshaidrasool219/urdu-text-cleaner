"""Roman Urdu Text Cleaner.

Cleans Roman Urdu / mixed Urdu-English text so it can be used for
sentiment analysis, chatbots and other NLP tasks.
"""
import re
import unicodedata

# Common Roman Urdu spelling variants -> one standard form
VARIANTS = {
    "hai": "hai", "hy": "hai", "h": "hai",
    "nahi": "nahi", "nhi": "nahi", "nai": "nahi",
    "bohat": "bohat", "boht": "bohat", "bht": "bohat",
    "acha": "acha", "achha": "acha", "accha": "acha",
    "kya": "kya", "kia": "kya",
    "mujhe": "mujhe", "mujhy": "mujhe", "mje": "mujhe",
    "tum": "tum", "tm": "tum",
    "karna": "karna", "krna": "karna",
    "raha": "raha", "rha": "raha",
    "rahi": "rahi", "rhi": "rahi",
    "shukriya": "shukriya", "shukria": "shukriya", "thnx": "shukriya", "thanks": "shukriya",
}

def clean_text(text: str) -> str:
    """Return a cleaned version of Roman Urdu text."""
    text = unicodedata.normalize("NFKC", text)
    text = text.lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)      # links
    text = re.sub(r"@\w+", " ", text)                        # mentions
    text = re.sub(r"#(\w+)", r"\1", text)                    # hashtags -> word
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)              # booohat -> boohat
    text = re.sub(r"[^a-z0-9\s]", " ", text)                 # punctuation
    words = [VARIANTS.get(w, w) for w in text.split()]
    return " ".join(words)

def tokenize(text: str) -> list:
    return clean_text(text).split()

if __name__ == "__main__":
    samples = [
        "Yaar ye bohattt acha hai!!! https://example.com",
        "Mujhy nhi pta k kia krna hai... @friend #help",
        "BOHT ACCHA kaam kiya tm ne, shukriya!!",
    ]
    for s in samples:
        print("Input :", s)
        print("Clean :", clean_text(s))
        print()
