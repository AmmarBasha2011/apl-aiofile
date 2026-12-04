"""مولّد تلقائياً — مكتبة aiofile لـ APL.

مكتبة aiofile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiofile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOFILE_FUNCS = {
    "يوفيل_وتيلس_اسينك_افتح": "aiofile.utils.async_open",
    "يوفيل_وتيلس_بيناري_ملف_غلاف": "aiofile.utils.BinaryFileWrapper",
    "يوفيل_وتيلس_بيناري_ملف_غلاف_اقرأ": "aiofile.utils.BinaryFileWrapper.read",
    "يوفيل_وتيلس_بيناري_ملف_غلاف_اكتب": "aiofile.utils.BinaryFileWrapper.write",
    "يوفيل_وتيلس_بيناري_ملف_غلاف_ريدلين": "aiofile.utils.BinaryFileWrapper.readline",
    "يوفيل_وتيلس_ريدير": "aiofile.utils.Reader",
    "يوفيل_وتيلس_ريدير_اقرأ_مقطع": "aiofile.utils.Reader.read_chunk",
    "يوفيل_وتيلس_سطر_ريدير": "aiofile.utils.LineReader",
    "يوفيل_وتيلس_سطر_ريدير_ريدلين": "aiofile.utils.LineReader.readline",
    "يوفيل_وتيلس_كلون": "aiofile.utils.clone",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس": "aiofile.utils.FileIOWrapperBase",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_أغلق": "aiofile.utils.FileIOWrapperBase.close",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_ابحث": "aiofile.utils.FileIOWrapperBase.seek",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_اقرأ": "aiofile.utils.FileIOWrapperBase.read",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_اكتب": "aiofile.utils.FileIOWrapperBase.write",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_تكرار_مقطّع": "aiofile.utils.FileIOWrapperBase.iter_chunked",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_تيل": "aiofile.utils.FileIOWrapperBase.tell",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_ريدلين": "aiofile.utils.FileIOWrapperBase.readline",
    "يوفيل_وتيلس_ملف_IO_غلاف_أساس_فلوش": "aiofile.utils.FileIOWrapperBase.flush",
    "يوفيل_وتيلس_ملف_IO_كلونير": "aiofile.utils.FileIOCloner",
    "يوفيل_وتيلس_نص_ملف_غلاف": "aiofile.utils.TextFileWrapper",
    "يوفيل_وتيلس_نص_ملف_غلاف_اقرأ": "aiofile.utils.TextFileWrapper.read",
    "يوفيل_وتيلس_نص_ملف_غلاف_اكتب": "aiofile.utils.TextFileWrapper.write",
    "يوفيل_وتيلس_نص_ملف_غلاف_ريدلين": "aiofile.utils.TextFileWrapper.readline",
    "يوفيل_وتيلس_وريتير": "aiofile.utils.Writer",
    "يوفيل_وتيلس_ونيكود_ريدير": "aiofile.utils.unicode_reader",
    "يوفيل_يو_AIO_ملف": "aiofile.aio.AIOFile",
    "يوفيل_يو_AIO_ملف_أغلق": "aiofile.aio.AIOFile.close",
    "يوفيل_يو_AIO_ملف_افتح": "aiofile.aio.AIOFile.open",
    "يوفيل_يو_AIO_ملف_اقرأ": "aiofile.aio.AIOFile.read",
    "يوفيل_يو_AIO_ملف_اقرأ_بايتات": "aiofile.aio.AIOFile.read_bytes",
    "يوفيل_يو_AIO_ملف_اكتب": "aiofile.aio.AIOFile.write",
    "يوفيل_يو_AIO_ملف_اكتب_بايتات": "aiofile.aio.AIOFile.write_bytes",
    "يوفيل_يو_AIO_ملف_ترونكات": "aiofile.aio.AIOFile.truncate",
    "يوفيل_يو_AIO_ملف_ديكود_بايتات": "aiofile.aio.AIOFile.decode_bytes",
    "يوفيل_يو_AIO_ملف_فدسينك": "aiofile.aio.AIOFile.fdsync",
    "يوفيل_يو_AIO_ملف_فروم_فب": "aiofile.aio.AIOFile.from_fp",
    "يوفيل_يو_AIO_ملف_فسينك": "aiofile.aio.AIOFile.fsync",
    "يوفيل_يو_AIO_ملف_فيلينو": "aiofile.aio.AIOFile.fileno",
    "يوفيل_يو_AIO_ملف_كلون": "aiofile.aio.AIOFile.clone",
    "يوفيل_يو_AIO_ملف_ينكود_بايتات": "aiofile.aio.AIOFile.encode_bytes",
    "يوفيل_يو_إنشاء_كونتيكست": "aiofile.aio.create_context",
    "يوفيل_يو_بارس_نمط": "aiofile.aio.parse_mode",
    "يوفيل_يو_جلب_افتراضي_كونتيكست": "aiofile.aio.get_default_context",
    "يوفيل_يو_ملف_نمط": "aiofile.aio.FileMode",
}

AIOFILE_CONSTS = {
    "يوفيل_وتيلس_ريدير_CHUNK_SIZE": "aiofile.utils.Reader.CHUNK_SIZE",
    "يوفيل_وتيلس_سطر_ريدير_CHUNK_SIZE": "aiofile.utils.LineReader.CHUNK_SIZE",
    "يوفيل_يو_AIO_FILE_NOT_وبينيد": "aiofile.aio.AIO_FILE_NOT_OPENED",
    "يوفيل_يو_AIO_FILE_كلوسيد": "aiofile.aio.AIO_FILE_CLOSED",
}

IMPORT_MODULES = ['aiofile', 'aiofile.aio', 'aiofile.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiofile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOFILE_HELP = [
    "# aiofile - مكتبة aiofile للغة APL",
]

_AIOFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiofile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOFILE_CONSTS:
        return AIOFILE_CONSTS[word]
    if word in AIOFILE_FUNCS:
        return AIOFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOFILE_TOKEN.sub(_aiofile_replace, text)
