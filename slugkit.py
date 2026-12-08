import re, unicodedata
def slugify(text, max_len=None):
    if not isinstance(text, str): raise TypeError("text must be str")
    if max_len is not None and max_len < 0: raise ValueError("max_len")
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    if max_len is not None: t = t[:max_len].rstrip("-")
    return t
