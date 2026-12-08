"""مولّد تلقائياً — مكتبة keywordx لـ APL.

مكتبة keywordx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية keywordx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KEYWORDX_FUNCS = {
    "كيوردكس_بيبيلين_يكستراكت": "keywordx.pipeline.extract",
    "كيوردكس_تشونكير_مقطع_فراسيس": "keywordx.chunker.chunk_phrases",
    "كيوردكس_ماتشير_سكور_مطابقات": "keywordx.matcher.score_matches",
    "كيوردكس_نير_يكستراكت_ستروكتوريد": "keywordx.ner.extract_structured",
    "كيوردكس_وتيلس_حمّل_سباسي_موديل": "keywordx.utils.load_spacy_model",
    "كيوردكس_وتيلس_كلين_نص": "keywordx.utils.clean_text",
    "كيوردكس_يدف_بويلد_يدف": "keywordx.idf.build_idf",
    "كيوردكس_يكستراكتور_كيورد_يكستراكتور": "keywordx.extractor.KeywordExtractor",
    "كيوردكس_يكستراكتور_كيورد_يكستراكتور_يكستراكت": "keywordx.extractor.KeywordExtractor.extract",
    "كيوردكس_يمبيدينجس_وهيتين": "keywordx.embeddings.whiten",
    "كيوردكس_يمبيدينجس_يمبيد_تيكستس": "keywordx.embeddings.embed_texts",
}

KEYWORDX_CONSTS = {
}

IMPORT_MODULES = ['keywordx', 'keywordx.chunker', 'keywordx.embeddings', 'keywordx.extractor', 'keywordx.idf', 'keywordx.matcher', 'keywordx.ner', 'keywordx.pipeline', 'keywordx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:keywordx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KEYWORDX_HELP = [
    "# keywordx - مكتبة keywordx للغة APL",
]

_KEYWORDX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _keywordx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KEYWORDX_CONSTS:
        return KEYWORDX_CONSTS[word]
    if word in KEYWORDX_FUNCS:
        return KEYWORDX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KEYWORDX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KEYWORDX_TOKEN.sub(_keywordx_replace, text)
