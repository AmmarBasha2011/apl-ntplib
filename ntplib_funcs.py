"""مولّد تلقائياً — مكتبة ntplib لـ APL.

مكتبة ntplib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ntplib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NTPLIB_FUNCS = {
    "نتبليب_NTP": "ntplib.NTP",
    "نتبليب_NTP_إحصاءات": "ntplib.NTPStats",
    "نتبليب_NTP_استثناء": "ntplib.NTPException",
    "نتبليب_NTP_باكيت": "ntplib.NTPPacket",
    "نتبليب_NTP_باكيت_إلى_بيانات": "ntplib.NTPPacket.to_data",
    "نتبليب_NTP_باكيت_فروم_بيانات": "ntplib.NTPPacket.from_data",
    "نتبليب_NTP_كلينت": "ntplib.NTPClient",
    "نتبليب_NTP_كلينت_ريكويست": "ntplib.NTPClient.request",
    "نتبليب_ريف_يد_إلى_نص": "ntplib.ref_id_to_text",
    "نتبليب_ستراتوم_إلى_نص": "ntplib.stratum_to_text",
    "نتبليب_سيستيم_إلى_نتب_وقت": "ntplib.system_to_ntp_time",
    "نتبليب_ليب_إلى_نص": "ntplib.leap_to_text",
    "نتبليب_نتب_إلى_سيستيم_وقت": "ntplib.ntp_to_system_time",
    "نتبليب_نمط_إلى_نص": "ntplib.mode_to_text",
}

NTPLIB_CONSTS = {
    "نتبليب_NTP_NTP_DELTA": "ntplib.NTP.NTP_DELTA",
}

IMPORT_MODULES = ['ntplib']
IMPORT_CHECK = r"(?<![\w.])(?:ntplib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NTPLIB_HELP = [
    "# ntplib - مكتبة ntplib للغة APL",
]

_NTPLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ntplib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NTPLIB_CONSTS:
        return NTPLIB_CONSTS[word]
    if word in NTPLIB_FUNCS:
        return NTPLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NTPLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NTPLIB_TOKEN.sub(_ntplib_replace, text)
