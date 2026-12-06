"""مولّد تلقائياً — مكتبة replit_object_storage لـ APL.

مكتبة replit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية replit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPLIT_OBJECT_STORAGE_FUNCS = {
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت": "replit.object_storage.client.Client",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_احذف": "replit.object_storage.client.Client.delete",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_انسخ": "replit.object_storage.client.Client.copy",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_دونلود_إلى_فيلينام": "replit.object_storage.client.Client.download_to_filename",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_دونلود_اس_بايتات": "replit.object_storage.client.Client.download_as_bytes",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_دونلود_اس_نص": "replit.object_storage.client.Client.download_as_text",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_قائمة": "replit.object_storage.client.Client.list",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_وبلود_فروم_بايتات": "replit.object_storage.client.Client.upload_from_bytes",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_وبلود_فروم_فيلينام": "replit.object_storage.client.Client.upload_from_filename",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_وبلود_فروم_نص": "replit.object_storage.client.Client.upload_from_text",
    "ريبليت_وبجيكت_ستوراج_كلينت_كلينت_يكسيستس": "replit.object_storage.client.Client.exists",
    "ريبليت_وبجيكت_ستوراج_وبجيكت_وبجيكت": "replit.object_storage.object.Object",
    "ريبليت_وبجيكت_ستوراج_يرورس_افتراضي_بوكيت_خطأ": "replit.object_storage.errors.DefaultBucketError",
    "ريبليت_وبجيكت_ستوراج_يرورس_بوكيت_نوت_فاوند_خطأ": "replit.object_storage.errors.BucketNotFoundError",
    "ريبليت_وبجيكت_ستوراج_يرورس_تو_كثير_ريكويستس_خطأ": "replit.object_storage.errors.TooManyRequestsError",
    "ريبليت_وبجيكت_ستوراج_يرورس_فوربيدين_خطأ": "replit.object_storage.errors.ForbiddenError",
    "ريبليت_وبجيكت_ستوراج_يرورس_وبجيكت_نوت_فاوند_خطأ": "replit.object_storage.errors.ObjectNotFoundError",
    "ريبليت_وبجيكت_ستوراج_يرورس_وناوثوريزيد_خطأ": "replit.object_storage.errors.UnauthorizedError",
}

REPLIT_OBJECT_STORAGE_CONSTS = {
    "ريبليت_وبجيكت_ستوراج_كلينت_ريبليت_افتراضي_بوكيت_URL": "replit.object_storage.client.REPLIT_DEFAULT_BUCKET_URL",
}

IMPORT_MODULES = ['replit', 'replit.object_storage.client', 'replit.object_storage.errors', 'replit.object_storage.object']
IMPORT_CHECK = r"(?<![\w.])(?:replit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPLIT_OBJECT_STORAGE_HELP = [
    "# replit_object_storage - مكتبة replit للغة APL",
]

_REPLIT_OBJECT_STORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _replit_object_storage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPLIT_OBJECT_STORAGE_CONSTS:
        return REPLIT_OBJECT_STORAGE_CONSTS[word]
    if word in REPLIT_OBJECT_STORAGE_FUNCS:
        return REPLIT_OBJECT_STORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPLIT_OBJECT_STORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPLIT_OBJECT_STORAGE_TOKEN.sub(_replit_object_storage_replace, text)
