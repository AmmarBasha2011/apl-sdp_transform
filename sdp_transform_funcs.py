"""مولّد تلقائياً — مكتبة sdp_transform لـ APL.

مكتبة sdp_transform للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sdp_transform، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SDP_TRANSFORM_FUNCS = {
    "سدب_ترانسفورم_بارسير_إلى_صحيح_يف_صحيح": "sdp_transform.parser.toIntIfInt",
    "سدب_ترانسفورم_بارسير_اتاتش_بروبيرتيس": "sdp_transform.parser.attachProperties",
    "سدب_ترانسفورم_بارسير_بارام_ريدوسير": "sdp_transform.parser.paramReducer",
    "سدب_ترانسفورم_بارسير_بارس": "sdp_transform.parser.parse",
    "سدب_ترانسفورم_بارسير_بارس_بارامس": "sdp_transform.parser.parseParams",
    "سدب_ترانسفورم_بارسير_بارس_بيلودس": "sdp_transform.parser.parsePayloads",
    "سدب_ترانسفورم_بارسير_بارس_ريج": "sdp_transform.parser.parseReg",
    "سدب_ترانسفورم_بارسير_بارس_ريموت_كانديداتيس": "sdp_transform.parser.parseRemoteCandidates",
    "سدب_ترانسفورم_بارسير_بارس_سيمولكاست_تدفق_قائمة": "sdp_transform.parser.parseSimulcastStreamList",
    "سدب_ترانسفورم_بارسير_بارس_يماج_اتريبوتيس": "sdp_transform.parser.parseImageAttributes",
    "سدب_ترانسفورم_وريتير_اكتب": "sdp_transform.writer.write",
    "سدب_ترانسفورم_وريتير_ماك_سطر": "sdp_transform.writer.makeLine",
}

SDP_TRANSFORM_CONSTS = {
}

IMPORT_MODULES = ['sdp_transform', 'sdp_transform.parser', 'sdp_transform.writer']
IMPORT_CHECK = r"(?<![\w.])(?:sdp_transform)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SDP_TRANSFORM_HELP = [
    "# sdp_transform - مكتبة sdp_transform للغة APL",
]

_SDP_TRANSFORM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sdp_transform_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SDP_TRANSFORM_CONSTS:
        return SDP_TRANSFORM_CONSTS[word]
    if word in SDP_TRANSFORM_FUNCS:
        return SDP_TRANSFORM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SDP_TRANSFORM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SDP_TRANSFORM_TOKEN.sub(_sdp_transform_replace, text)
