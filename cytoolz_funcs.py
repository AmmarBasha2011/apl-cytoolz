"""مولّد تلقائياً — مكتبة cytoolz لـ APL.

مكتبة cytoolz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cytoolz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CYTOOLZ_FUNCS = {
    "سيتولز_ريسيبيس_بارتيتيونبي": "cytoolz.recipes.partitionby",
    "سيتولز_فونكتولز_جوكست": "cytoolz.functoolz.juxt",
    "سيتولز_فونكتولز_كوري": "cytoolz.functoolz.curry",
    "سيتولز_فونكتولز_كوري_استدعاء": "cytoolz.functoolz.curry.call",
    "سيتولز_فونكتولز_كوري_بيند": "cytoolz.functoolz.curry.bind",
    "سيتولز_فونكتولز_كومبليمينت": "cytoolz.functoolz.complement",
    "سيتولز_فونكتولز_كومبوس": "cytoolz.functoolz.Compose",
    "سيتولز_فونكتولز_يكسيبتس": "cytoolz.functoolz.excepts",
    "سيتولز_يتيرتولز_احذف": "cytoolz.itertoolz.remove",
    "سيتولز_يتيرتولز_تشابك": "cytoolz.itertoolz.interleave",
    "سيتولز_يتيرتولز_راكم": "cytoolz.itertoolz.accumulate",
    "سيتولز_يتيرتولز_عشوائي_عينة": "cytoolz.itertoolz.random_sample",
    "سيتولز_يتيرتولز_قسّم_كل": "cytoolz.itertoolz.partition_all",
    "سيتولز_يتيرتولز_كرر": "cytoolz.itertoolz.iterate",
    "سيتولز_يتيرتولز_منزلق_نافذة": "cytoolz.itertoolz.sliding_window",
    "سيتولز_يتيرتولز_ينتيربوس": "cytoolz.itertoolz.interpose",
}

CYTOOLZ_CONSTS = {
    "سيتولز_كومباتيبيليتي_PY3": "cytoolz.compatibility.PY3",
    "سيتولز_كومباتيبيليتي_PY34": "cytoolz.compatibility.PY34",
    "سيتولز_كومباتيبيليتي_PYPY": "cytoolz.compatibility.PYPY",
}

IMPORT_MODULES = ['cytoolz', 'cytoolz.compatibility', 'cytoolz.functoolz', 'cytoolz.itertoolz', 'cytoolz.recipes']
IMPORT_CHECK = r"(?<![\w.])(?:cytoolz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CYTOOLZ_HELP = [
    "# cytoolz - مكتبة cytoolz للغة APL",
]

_CYTOOLZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cytoolz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CYTOOLZ_CONSTS:
        return CYTOOLZ_CONSTS[word]
    if word in CYTOOLZ_FUNCS:
        return CYTOOLZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CYTOOLZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CYTOOLZ_TOKEN.sub(_cytoolz_replace, text)
