"""مولّد تلقائياً — مكتبة lzstring لـ APL.

مكتبة lzstring للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lzstring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LZSTRING_FUNCS = {
    "لزسترينج_LZ_نص": "lzstring.LZString",
    "لزسترينج_LZ_نص_ديكومبريس": "lzstring.LZString.decompress",
    "لزسترينج_LZ_نص_ديكومبريس_فروم_UTF_16": "lzstring.LZString.decompressFromUTF16",
    "لزسترينج_LZ_نص_ديكومبريس_فروم_أساس_64": "lzstring.LZString.decompressFromBase64",
    "لزسترينج_LZ_نص_كومبريس": "lzstring.LZString.compress",
    "لزسترينج_LZ_نص_كومبريس_إلى_UTF_16": "lzstring.LZString.compressToUTF16",
    "لزسترينج_LZ_نص_كومبريس_إلى_أساس_64": "lzstring.LZString.compressToBase64",
}

LZSTRING_CONSTS = {
}

IMPORT_MODULES = ['lzstring']
IMPORT_CHECK = r"(?<![\w.])(?:lzstring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LZSTRING_HELP = [
    "# lzstring - مكتبة lzstring للغة APL",
]

_LZSTRING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lzstring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LZSTRING_CONSTS:
        return LZSTRING_CONSTS[word]
    if word in LZSTRING_FUNCS:
        return LZSTRING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LZSTRING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LZSTRING_TOKEN.sub(_lzstring_replace, text)
