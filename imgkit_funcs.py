"""مولّد تلقائياً — مكتبة imgkit لـ APL.

مكتبة imgkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imgkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMGKIT_FUNCS = {
    "يمجكيت_ابي_إعداد": "imgkit.api.config",
    "يمجكيت_ابي_فروم_ملف": "imgkit.api.from_file",
    "يمجكيت_ابي_فروم_نص": "imgkit.api.from_string",
    "يمجكيت_ابي_فروم_ورل": "imgkit.api.from_url",
    "يمجكيت_ساورك_ساورك": "imgkit.source.Source",
    "يمجكيت_ساورك_ساورك_إلى_س": "imgkit.source.Source.to_s",
    "يمجكيت_ساورك_ساورك_تشيك_فيليس": "imgkit.source.Source.checkFiles",
    "يمجكيت_ساورك_ساورك_هل_ملف": "imgkit.source.Source.isFile",
    "يمجكيت_ساورك_ساورك_هل_ملف_وبج": "imgkit.source.Source.isFileObj",
    "يمجكيت_ساورك_ساورك_هل_نص": "imgkit.source.Source.isString",
    "يمجكيت_ساورك_ساورك_هل_ورل": "imgkit.source.Source.isUrl",
    "يمجكيت_يمجكيت_IMG_كيت": "imgkit.imgkit.IMGKit",
    "يمجكيت_يمجكيت_IMG_كيت_إلى_يمج": "imgkit.imgkit.IMGKit.to_img",
    "يمجكيت_يمجكيت_IMG_كيت_كوماند": "imgkit.imgkit.IMGKit.command",
}

IMGKIT_CONSTS = {
}

IMPORT_MODULES = ['imgkit', 'imgkit.api', 'imgkit.config', 'imgkit.imgkit', 'imgkit.source']
IMPORT_CHECK = r"(?<![\w.])(?:imgkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMGKIT_HELP = [
    "# imgkit - مكتبة imgkit للغة APL",
]

_IMGKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imgkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMGKIT_CONSTS:
        return IMGKIT_CONSTS[word]
    if word in IMGKIT_FUNCS:
        return IMGKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMGKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMGKIT_TOKEN.sub(_imgkit_replace, text)
