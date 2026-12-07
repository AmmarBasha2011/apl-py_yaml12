"""مولّد تلقائياً — مكتبة py_yaml12 لـ APL.

مكتبة yaml12 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yaml12، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_YAML12_FUNCS = {
    "يامل_12_يامل": "yaml12.Yaml",
    "يامل_12_يامل_12_اقرأ_يامل": "yaml12.yaml12.read_yaml",
    "يامل_12_يامل_12_اكتب_يامل": "yaml12.yaml12.write_yaml",
    "يامل_12_يامل_12_بارس_يامل": "yaml12.yaml12.parse_yaml",
    "يامل_12_يامل_12_فورمات_يامل": "yaml12.yaml12.format_yaml",
}

PY_YAML12_CONSTS = {
}

IMPORT_MODULES = ['yaml12', 'yaml12.yaml12']
IMPORT_CHECK = r"(?<![\w.])(?:yaml12)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_YAML12_HELP = [
    "# py_yaml12 - مكتبة yaml12 للغة APL",
]

_PY_YAML12_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_yaml12_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_YAML12_CONSTS:
        return PY_YAML12_CONSTS[word]
    if word in PY_YAML12_FUNCS:
        return PY_YAML12_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_YAML12_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_YAML12_TOKEN.sub(_py_yaml12_replace, text)
