import re
def tokenize(sentence):
    sentence = sentence.lower()
    tokens = re.findall(r"[a-z0-9à-öø-ÿ]+", sentence, flags=re.IGNORECASE)
    return tokens

   