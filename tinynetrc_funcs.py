"""مولّد تلقائياً — مكتبة tinynetrc لـ APL.

مكتبة tinynetrc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tinynetrc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TINYNETRC_FUNCS = {
    "تينينيترك_ديديكتيفي_ماتشينيس": "tinynetrc.dedictify_machines",
    "تينينيترك_ديكتيفي_هوستس": "tinynetrc.dictify_hosts",
    "تينينيترك_نيترك": "tinynetrc.Netrc",
    "تينينيترك_نيترك_اوثينتيكاتورس": "tinynetrc.Netrc.authenticators",
    "تينينيترك_نيترك_ساف": "tinynetrc.Netrc.save",
    "تينينيترك_نيترك_فورمات": "tinynetrc.Netrc.format",
}

TINYNETRC_CONSTS = {
}

IMPORT_MODULES = ['tinynetrc']
IMPORT_CHECK = r"(?<![\w.])(?:tinynetrc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TINYNETRC_HELP = [
    "# tinynetrc - مكتبة tinynetrc للغة APL",
]

_TINYNETRC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tinynetrc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TINYNETRC_CONSTS:
        return TINYNETRC_CONSTS[word]
    if word in TINYNETRC_FUNCS:
        return TINYNETRC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TINYNETRC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TINYNETRC_TOKEN.sub(_tinynetrc_replace, text)
