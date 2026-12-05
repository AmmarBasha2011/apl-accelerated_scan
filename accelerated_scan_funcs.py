"""مولّد تلقائياً — مكتبة accelerated_scan لـ APL.

مكتبة accelerated_scan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية accelerated_scan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACCELERATED_SCAN_FUNCS = {
    "اكسيليراتيد_سكان_ريف_سكان": "accelerated_scan.ref.scan",
    "اكسيليراتيد_سكان_ريف_سكان_1": "accelerated_scan.ref.scan1",
    "اكسيليراتيد_سكان_ريف_قسّم": "accelerated_scan.ref.split",
    "اكسيليراتيد_سكان_ريف_ميرج": "accelerated_scan.ref.merge",
    "اكسيليراتيد_سكان_سكالار_سكان": "accelerated_scan.scalar.Scan",
    "اكسيليراتيد_سكان_سكالار_سكان_2": "accelerated_scan.scalar.scan",
    "اكسيليراتيد_سكان_سكالار_سكان_باكوارد": "accelerated_scan.scalar.Scan.backward",
    "اكسيليراتيد_سكان_سكالار_سكان_فوروارد": "accelerated_scan.scalar.Scan.forward",
    "اكسيليراتيد_سكان_كومبليكس_سكان": "accelerated_scan.complex.Scan",
    "اكسيليراتيد_سكان_كومبليكس_سكان_2": "accelerated_scan.complex.scan",
    "اكسيليراتيد_سكان_كومبليكس_سكان_باكوارد": "accelerated_scan.complex.Scan.backward",
    "اكسيليراتيد_سكان_كومبليكس_سكان_فوروارد": "accelerated_scan.complex.Scan.forward",
}

ACCELERATED_SCAN_CONSTS = {
}

IMPORT_MODULES = ['accelerated_scan', 'accelerated_scan.complex', 'accelerated_scan.ref', 'accelerated_scan.scalar']
IMPORT_CHECK = r"(?<![\w.])(?:accelerated_scan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACCELERATED_SCAN_HELP = [
    "# accelerated_scan - مكتبة accelerated_scan للغة APL",
]

_ACCELERATED_SCAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _accelerated_scan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACCELERATED_SCAN_CONSTS:
        return ACCELERATED_SCAN_CONSTS[word]
    if word in ACCELERATED_SCAN_FUNCS:
        return ACCELERATED_SCAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACCELERATED_SCAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACCELERATED_SCAN_TOKEN.sub(_accelerated_scan_replace, text)
