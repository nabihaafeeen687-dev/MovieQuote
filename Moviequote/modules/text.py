import re

TOKEN_PATTERN = re.compile(r"[^\W_]+(?:['’][^\W_]+)*|[^\w\s]", re.UNICODE)


def tokenize(text):
    """Split text into lowercase word and punctuation tokens."""
    return [token.casefold() for token in TOKEN_PATTERN.findall(text)]


def detokenize(tokens):
    """Join tokens with readable spacing around punctuation."""
    text = ""
    closing = {".", ",", "!", "?", ":", ";", "%", ")", "]", "}"}
    opening = {"(", "[", "{"}

    for token in tokens:
        if not text or token in closing or text[-1] in opening:
            text += token
        else:
            text += " " + token
    return text
