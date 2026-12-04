"""مولّد تلقائياً — مكتبة better_profanity لـ APL.

مكتبة better_profanity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية better_profanity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BETTER_PROFANITY_FUNCS = {
    "بيتير_بروفانيتي_بيتير_بروفانيتي_بروفانيتي": "better_profanity.better_profanity.Profanity",
    "بيتير_بروفانيتي_بيتير_بروفانيتي_بروفانيتي_أضف_سينسور_كلمات": "better_profanity.better_profanity.Profanity.add_censor_words",
    "بيتير_بروفانيتي_بيتير_بروفانيتي_بروفانيتي_حمّل_سينسور_كلمات": "better_profanity.better_profanity.Profanity.load_censor_words",
    "بيتير_بروفانيتي_بيتير_بروفانيتي_بروفانيتي_حمّل_سينسور_كلمات_فروم_ملف": "better_profanity.better_profanity.Profanity.load_censor_words_from_file",
    "بيتير_بروفانيتي_بيتير_بروفانيتي_بروفانيتي_سينسور": "better_profanity.better_profanity.Profanity.censor",
    "بيتير_بروفانيتي_بيتير_بروفانيتي_بروفانيتي_يحتوي_بروفانيتي": "better_profanity.better_profanity.Profanity.contains_profanity",
    "بيتير_بروفانيتي_فارينج_نص_فارينج_نص": "better_profanity.varying_string.VaryingString",
    "بيتير_بروفانيتي_وتيلس_أي_التالي_كلمات_فورم_سوير_كلمة": "better_profanity.utils.any_next_words_form_swear_word",
    "بيتير_بروفانيتي_وتيلس_اقرأ_وردليست": "better_profanity.utils.read_wordlist",
    "بيتير_بروفانيتي_وتيلس_جلب_ريبلاسيمينت_فور_سوير_كلمة": "better_profanity.utils.get_replacement_for_swear_word",
    "بيتير_بروفانيتي_وتيلس_جلب_كومبليت_مسار_من_ملف": "better_profanity.utils.get_complete_path_of_file",
}

BETTER_PROFANITY_CONSTS = {
}

IMPORT_MODULES = ['better_profanity', 'better_profanity.better_profanity', 'better_profanity.utils', 'better_profanity.varying_string']
IMPORT_CHECK = r"(?<![\w.])(?:better_profanity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BETTER_PROFANITY_HELP = [
    "# better_profanity - مكتبة better_profanity للغة APL",
]

_BETTER_PROFANITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _better_profanity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BETTER_PROFANITY_CONSTS:
        return BETTER_PROFANITY_CONSTS[word]
    if word in BETTER_PROFANITY_FUNCS:
        return BETTER_PROFANITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BETTER_PROFANITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BETTER_PROFANITY_TOKEN.sub(_better_profanity_replace, text)
