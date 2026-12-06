"""مولّد تلقائياً — مكتبة mo_imports لـ APL.

مكتبة mo_imports للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mo_imports، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MO_IMPORTS_FUNCS = {
    "مو_يمبورتس_تأخير_يمبورت": "mo_imports.delay_import",
    "مو_يمبورتس_ديليد_قيمة": "mo_imports.DelayedValue",
    "مو_يمبورتس_ديليد_يمبورت": "mo_imports.DelayedImport",
    "مو_يمبورتس_وركير": "mo_imports.worker",
    "مو_يمبورتس_ونيكس_إلى_تاريخ": "mo_imports.unix_to_date",
    "مو_يمبورتس_يكسبورت": "mo_imports.export",
    "مو_يمبورتس_يكسبيكت": "mo_imports.expect",
    "مو_يمبورتس_يكسبيكتينج": "mo_imports.Expecting",
}

MO_IMPORTS_CONSTS = {
    "مو_يمبورتس_DEBUG": "mo_imports.DEBUG",
    "مو_يمبورتس_WAIT_FOR_يكسبورت": "mo_imports.WAIT_FOR_EXPORT",
}

IMPORT_MODULES = ['mo_imports']
IMPORT_CHECK = r"(?<![\w.])(?:mo_imports)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MO_IMPORTS_HELP = [
    "# mo_imports - مكتبة mo_imports للغة APL",
]

_MO_IMPORTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mo_imports_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MO_IMPORTS_CONSTS:
        return MO_IMPORTS_CONSTS[word]
    if word in MO_IMPORTS_FUNCS:
        return MO_IMPORTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MO_IMPORTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MO_IMPORTS_TOKEN.sub(_mo_imports_replace, text)
