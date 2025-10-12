import re
def tokenize(sentence):
    sentence = sentence.lower()
    tokens= re.findall(r"[a-z0-9]+", sentence)
    return tokens

   