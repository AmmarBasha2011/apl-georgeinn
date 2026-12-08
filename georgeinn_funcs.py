"""مولّد تلقائياً — مكتبة georgeinn لـ APL.

مكتبة math_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية math_lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEORGEINN_FUNCS = {
    "ماث_ليب_ادفانسيد_ماث_بوير": "math_lib.advanced_math.power",
    "ماث_ليب_ادفانسيد_ماث_سقرت": "math_lib.advanced_math.sqrt",
    "ماث_ليب_ادفانسيد_ماث_فاكتوريال": "math_lib.advanced_math.factorial",
    "ماث_ليب_ادفانسيد_ماث_هل_بريم": "math_lib.advanced_math.is_prime",
    "ماث_ليب_باسيك_ماث_أضف": "math_lib.basic_math.add",
    "ماث_ليب_باسيك_ماث_ديفيد": "math_lib.basic_math.divide",
    "ماث_ليب_باسيك_ماث_سوبتراكت": "math_lib.basic_math.subtract",
    "ماث_ليب_باسيك_ماث_مولتيبلي": "math_lib.basic_math.multiply",
}

GEORGEINN_CONSTS = {
}

IMPORT_MODULES = ['math_lib', 'math_lib.advanced_math', 'math_lib.basic_math']
IMPORT_CHECK = r"(?<![\w.])(?:math_lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEORGEINN_HELP = [
    "# georgeinn - مكتبة math_lib للغة APL",
]

_GEORGEINN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _georgeinn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEORGEINN_CONSTS:
        return GEORGEINN_CONSTS[word]
    if word in GEORGEINN_FUNCS:
        return GEORGEINN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEORGEINN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEORGEINN_TOKEN.sub(_georgeinn_replace, text)
