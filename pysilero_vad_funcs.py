"""مولّد تلقائياً — مكتبة pysilero_vad لـ APL.

مكتبة pysilero_vad للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysilero_vad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSILERO_VAD_FUNCS = {
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور": "pysilero_vad.SileroVoiceActivityDetector",
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور_بروسيس_تشونكس": "pysilero_vad.SileroVoiceActivityDetector.process_chunks",
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور_بروسيس_سامبليس": "pysilero_vad.SileroVoiceActivityDetector.process_samples",
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور_بروسيس_مقطع": "pysilero_vad.SileroVoiceActivityDetector.process_chunk",
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور_ريسيت": "pysilero_vad.SileroVoiceActivityDetector.reset",
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور_مقطع_بايتات": "pysilero_vad.SileroVoiceActivityDetector.chunk_bytes",
    "بيسيليرو_فاد_سيليرو_فويك_اكتيفيتي_ديتيكتور_مقطع_سامبليس": "pysilero_vad.SileroVoiceActivityDetector.chunk_samples",
    "بيسيليرو_فاد_ينفاليد_مقطع_حجم_خطأ": "pysilero_vad.InvalidChunkSizeError",
}

PYSILERO_VAD_CONSTS = {
    "بيسيليرو_فاد_CPU_فيتوريس": "pysilero_vad.CPU_FEATURES",
}

IMPORT_MODULES = ['_silero_vad', 'pysilero_vad']
IMPORT_CHECK = r"(?<![\w.])(?:pysilero_vad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSILERO_VAD_HELP = [
    "# pysilero_vad - مكتبة pysilero_vad للغة APL",
]

_PYSILERO_VAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysilero_vad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSILERO_VAD_CONSTS:
        return PYSILERO_VAD_CONSTS[word]
    if word in PYSILERO_VAD_FUNCS:
        return PYSILERO_VAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSILERO_VAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSILERO_VAD_TOKEN.sub(_pysilero_vad_replace, text)
