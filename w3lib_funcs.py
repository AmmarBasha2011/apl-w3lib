"""مولّد تلقائياً — مكتبة w3lib لـ APL.

أدوات الويب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية w3lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

W3LIB_FUNCS = {
    "دبليو3_هتب_باسيك_اوث_هيدير": "w3lib.http.basic_auth_header",
    "دبليو3_هتب_هيديرس_راو_إلى_قاموس": "w3lib.http.headers_raw_to_dict",
    "دبليو3_هتب_هيديرس_قاموس_إلى_راو": "w3lib.http.headers_dict_to_raw",
    "دبليو3_هتمل_احذف_تاجس": "w3lib.html.remove_tags",
    "دبليو3_هتمل_احذف_تاجس_ويث_كونتينت": "w3lib.html.remove_tags_with_content",
    "دبليو3_هتمل_احذف_كومينتس": "w3lib.html.remove_comments",
    "دبليو3_هتمل_جلب_أساس_ورل": "w3lib.html.get_base_url",
    "دبليو3_هتمل_جلب_ميتا_ريفريش": "w3lib.html.get_meta_refresh",
    "دبليو3_هتمل_ريبلاك_تاجس": "w3lib.html.replace_tags",
    "دبليو3_هتمل_ريبلاك_يسكاب_تشارس": "w3lib.html.replace_escape_chars",
    "دبليو3_هتمل_ريبلاك_ينتيتيس": "w3lib.html.replace_entities",
    "دبليو3_هتمل_ستريب_هتمل_5_وهيتيسباك": "w3lib.html.strip_html5_whitespace",
    "دبليو3_هتمل_ونكوت_ماركوب": "w3lib.html.unquote_markup",
    "دبليو3_هتمل_يملك_ينتيتيس": "w3lib.html.has_entities",
    "دبليو3_وتيل_إلى_بايتات": "w3lib.util.to_bytes",
    "دبليو3_ورل_أضف_هتب_يف_نو_ستشيم": "w3lib.url.add_http_if_no_scheme",
    "دبليو3_ورل_أضف_ور_ريبلاك_باراميتير": "w3lib.url.add_or_replace_parameter",
    "دبليو3_ورل_أضف_ور_ريبلاك_باراميتيرس": "w3lib.url.add_or_replace_parameters",
    "دبليو3_ورل_أي_إلى_وري": "w3lib.url.any_to_uri",
    "دبليو3_ورل_بارس_بيانات_URI_نتيجة": "w3lib.url.ParseDataURIResult",
    "دبليو3_ورل_بارس_بيانات_وري": "w3lib.url.parse_data_uri",
    "دبليو3_ورل_بارس_قسل_إلى_بايتات": "w3lib.url.parse_qsl_to_bytes",
    "دبليو3_ورل_بارس_ورل": "w3lib.url.parse_url",
    "دبليو3_ورل_ساف_دونلود_ورل": "w3lib.url.safe_download_url",
    "دبليو3_ورل_ساف_ورل_نص": "w3lib.url.safe_url_string",
    "دبليو3_ورل_كانونيكاليز_ورل": "w3lib.url.canonicalize_url",
    "دبليو3_ورل_مسار_إلى_ملف_وري": "w3lib.url.path_to_file_uri",
    "دبليو3_ورل_ملف_وري_إلى_مسار": "w3lib.url.file_uri_to_path",
    "دبليو3_ورل_هل_ورل": "w3lib.url.is_url",
    "دبليو3_ورل_ورل_كويري_باراميتير": "w3lib.url.url_query_parameter",
    "دبليو3_ورل_ورل_كويري_كلينير": "w3lib.url.url_query_cleaner",
    "دبليو3_ينكودينج_إلى_ونيكود": "w3lib.encoding.to_unicode",
    "دبليو3_ينكودينج_اقرأ_بوم": "w3lib.encoding.read_bom",
    "دبليو3_ينكودينج_هتب_كونتينت_نوع_ينكودينج": "w3lib.encoding.http_content_type_encoding",
    "دبليو3_ينكودينج_هتمل_إلى_ونيكود": "w3lib.encoding.html_to_unicode",
    "دبليو3_ينكودينج_هتمل_بودي_ديكلاريد_ينكودينج": "w3lib.encoding.html_body_declared_encoding",
    "دبليو3_ينكودينج_هتمل_ينكودينج": "w3lib.encoding.html_encoding",
}

W3LIB_CONSTS = {
    "دبليو3_هتمل_HTML5_وهيتيسباك": "w3lib.html.HTML5_WHITESPACE",
    "دبليو3_هتمل_TYPE_تشيكينج": "w3lib.html.TYPE_CHECKING",
    "دبليو3_ورل_TYPE_تشيكينج": "w3lib.url.TYPE_CHECKING",
    "دبليو3_ورل_رفك3986_GEN_ديليمس": "w3lib.url.RFC3986_GEN_DELIMS",
    "دبليو3_ورل_رفك3986_SUB_ديليمس": "w3lib.url.RFC3986_SUB_DELIMS",
    "دبليو3_ورل_رفك3986_ريسيرفيد": "w3lib.url.RFC3986_RESERVED",
    "دبليو3_ورل_رفك3986_وسيرينفو_SAFE_CHARS": "w3lib.url.RFC3986_USERINFO_SAFE_CHARS",
    "دبليو3_ورل_رفك3986_ونريسيرفيد": "w3lib.url.RFC3986_UNRESERVED",
    "دبليو3_ينكودينج_TYPE_تشيكينج": "w3lib.encoding.TYPE_CHECKING",
}

IMPORT_MODULES = ['w3lib', 'w3lib.encoding', 'w3lib.html', 'w3lib.http', 'w3lib.url', 'w3lib.util']
IMPORT_CHECK = r"(?<![\w.])(?:w3lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

W3LIB_HELP = [
    "# w3lib - أدوات الويب",
]

_W3LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _w3lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in W3LIB_CONSTS:
        return W3LIB_CONSTS[word]
    if word in W3LIB_FUNCS:
        return W3LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def W3LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _W3LIB_TOKEN.sub(_w3lib_replace, text)
