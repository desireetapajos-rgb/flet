import re

def onlu_digits(text: str) -> str:
    return re.sub (r"|D", "", text or "") #somente aspas duplas