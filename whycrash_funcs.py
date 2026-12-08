"""مولّد تلقائياً — مكتبة whycrash لـ APL.

مكتبة WhyCrash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية WhyCrash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHYCRASH_FUNCS = {
    "وهي_كراش_بدء_ديبوج": "WhyCrash.start_debug",
    "وهي_كراش_ديبوج": "WhyCrash.debug",
    "وهي_كراش_كاتش_بلوك": "WhyCrash.catch_block",
    "وهي_كراش_كاتش_يرورس": "WhyCrash.catch_errors",
    "وهي_كراش_نهاية_ديبوج": "WhyCrash.end_debug",
}

WHYCRASH_CONSTS = {
}

IMPORT_MODULES = ['WhyCrash']
IMPORT_CHECK = r"(?<![\w.])(?:WhyCrash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHYCRASH_HELP = [
    "# whycrash - مكتبة WhyCrash للغة APL",
]

_WHYCRASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whycrash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHYCRASH_CONSTS:
        return WHYCRASH_CONSTS[word]
    if word in WHYCRASH_FUNCS:
        return WHYCRASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHYCRASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHYCRASH_TOKEN.sub(_whycrash_replace, text)
