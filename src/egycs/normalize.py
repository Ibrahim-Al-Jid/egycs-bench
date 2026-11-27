"""Arabic text normalisation used before WER/CER. Latin text is lowercased, not altered."""
import re
import unicodedata

_DIACRITICS = re.compile("[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")
_TATWEEL = "\u0640"
_PUNCT = re.compile(r"[^\w\s]", re.UNICODE)
_ARABIC_DIGITS = str.maketrans("\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669",
                               "0123456789")


def normalize(text: str) -> str:
    t = unicodedata.normalize("NFKC", text)
    t = _DIACRITICS.sub("", t)
    t = t.replace(_TATWEEL, "")
    t = re.sub("[\u0623\u0625\u0622\u0671]", "\u0627", t)  # alef variants -> bare alef
    t = t.replace("\u0629", "\u0647")                        # ta marbuta -> ha
    t = t.replace("\u0649", "\u064A")                        # alef maqsura -> ya
    t = t.translate(_ARABIC_DIGITS)
    t = t.lower()
    t = _PUNCT.sub(" ", t.replace("_", " "))
    return re.sub(r"\s+", " ", t).strip()
