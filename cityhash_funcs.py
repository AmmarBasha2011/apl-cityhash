"""مولّد تلقائياً — مكتبة cityhash لـ APL.

مكتبة cityhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cityhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CITYHASH_FUNCS = {
    "سيتيهاش_سيتي_هاش_128": "cityhash.CityHash128",
    "سيتيهاش_سيتي_هاش_128_ويث_سيد": "cityhash.CityHash128WithSeed",
    "سيتيهاش_سيتي_هاش_32": "cityhash.CityHash32",
    "سيتيهاش_سيتي_هاش_64": "cityhash.CityHash64",
    "سيتيهاش_سيتي_هاش_64_ويث_سيد": "cityhash.CityHash64WithSeed",
    "سيتيهاش_سيتي_هاش_64_ويث_سيدس": "cityhash.CityHash64WithSeeds",
}

CITYHASH_CONSTS = {
}

IMPORT_MODULES = ['cityhash']
IMPORT_CHECK = r"(?<![\w.])(?:cityhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CITYHASH_HELP = [
    "# cityhash - مكتبة cityhash للغة APL",
]

_CITYHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cityhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CITYHASH_CONSTS:
        return CITYHASH_CONSTS[word]
    if word in CITYHASH_FUNCS:
        return CITYHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CITYHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CITYHASH_TOKEN.sub(_cityhash_replace, text)
