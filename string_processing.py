import re
def tokenize(sentence):
    sentence = sentence.lower()
    tokens= re.findall(r"\b\w+'\w+|\w+\b", sentence)
    return tokens

   