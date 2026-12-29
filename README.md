Last updated: 2026-12-01

# مكتبة w3lib للغة APL

أدوات الويب. كلمات عربية للغة APL تلف حزمة Python الحقيقية `w3lib`.

## التثبيت

```
عمار مكتبة تحميل w3lib
```

أو من داخل مشروعك:

```apl
استورد w3lib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `w3lib`، فلازم تكون متسطبة:

```
pip install w3lib
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 37، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دبليو3_هتب_باسيك_اوث_هيدير` | `w3lib.http.basic_auth_header` | دالة |
| `دبليو3_هتب_هيديرس_راو_إلى_قاموس` | `w3lib.http.headers_raw_to_dict` | دالة |
| `دبليو3_هتب_هيديرس_قاموس_إلى_راو` | `w3lib.http.headers_dict_to_raw` | دالة |
| `دبليو3_هتمل_احذف_تاجس` | `w3lib.html.remove_tags` | دالة |
| `دبليو3_هتمل_احذف_تاجس_ويث_كونتينت` | `w3lib.html.remove_tags_with_content` | دالة |
| `دبليو3_هتمل_احذف_كومينتس` | `w3lib.html.remove_comments` | دالة |
| `دبليو3_هتمل_جلب_أساس_ورل` | `w3lib.html.get_base_url` | دالة |
| `دبليو3_هتمل_جلب_ميتا_ريفريش` | `w3lib.html.get_meta_refresh` | دالة |
| `دبليو3_هتمل_ريبلاك_تاجس` | `w3lib.html.replace_tags` | دالة |
| `دبليو3_هتمل_ريبلاك_يسكاب_تشارس` | `w3lib.html.replace_escape_chars` | دالة |
| `دبليو3_هتمل_ريبلاك_ينتيتيس` | `w3lib.html.replace_entities` | دالة |
| `دبليو3_هتمل_ستريب_هتمل_5_وهيتيسباك` | `w3lib.html.strip_html5_whitespace` | دالة |
| `دبليو3_هتمل_ونكوت_ماركوب` | `w3lib.html.unquote_markup` | دالة |
| `دبليو3_هتمل_يملك_ينتيتيس` | `w3lib.html.has_entities` | دالة |
| `دبليو3_وتيل_إلى_بايتات` | `w3lib.util.to_bytes` | دالة |
| `دبليو3_ورل_أضف_هتب_يف_نو_ستشيم` | `w3lib.url.add_http_if_no_scheme` | دالة |
| `دبليو3_ورل_أضف_ور_ريبلاك_باراميتير` | `w3lib.url.add_or_replace_parameter` | دالة |
| `دبليو3_ورل_أضف_ور_ريبلاك_باراميتيرس` | `w3lib.url.add_or_replace_parameters` | دالة |
| `دبليو3_ورل_أي_إلى_وري` | `w3lib.url.any_to_uri` | دالة |
| `دبليو3_ورل_بارس_بيانات_URI_نتيجة` | `w3lib.url.ParseDataURIResult` | دالة |
| `دبليو3_ورل_بارس_بيانات_وري` | `w3lib.url.parse_data_uri` | دالة |
| `دبليو3_ورل_بارس_قسل_إلى_بايتات` | `w3lib.url.parse_qsl_to_bytes` | دالة |
| `دبليو3_ورل_بارس_ورل` | `w3lib.url.parse_url` | دالة |
| `دبليو3_ورل_ساف_دونلود_ورل` | `w3lib.url.safe_download_url` | دالة |
| `دبليو3_ورل_ساف_ورل_نص` | `w3lib.url.safe_url_string` | دالة |
| `دبليو3_ورل_كانونيكاليز_ورل` | `w3lib.url.canonicalize_url` | دالة |
| `دبليو3_ورل_مسار_إلى_ملف_وري` | `w3lib.url.path_to_file_uri` | دالة |
| `دبليو3_ورل_ملف_وري_إلى_مسار` | `w3lib.url.file_uri_to_path` | دالة |
| `دبليو3_ورل_هل_ورل` | `w3lib.url.is_url` | دالة |
| `دبليو3_ورل_ورل_كويري_باراميتير` | `w3lib.url.url_query_parameter` | دالة |
| `دبليو3_ورل_ورل_كويري_كلينير` | `w3lib.url.url_query_cleaner` | دالة |
| `دبليو3_ينكودينج_إلى_ونيكود` | `w3lib.encoding.to_unicode` | دالة |
| `دبليو3_ينكودينج_اقرأ_بوم` | `w3lib.encoding.read_bom` | دالة |
| `دبليو3_ينكودينج_هتب_كونتينت_نوع_ينكودينج` | `w3lib.encoding.http_content_type_encoding` | دالة |
| `دبليو3_ينكودينج_هتمل_إلى_ونيكود` | `w3lib.encoding.html_to_unicode` | دالة |
| `دبليو3_ينكودينج_هتمل_بودي_ديكلاريد_ينكودينج` | `w3lib.encoding.html_body_declared_encoding` | دالة |
| `دبليو3_ينكودينج_هتمل_ينكودينج` | `w3lib.encoding.html_encoding` | دالة |
| `دبليو3_هتمل_HTML5_وهيتيسباك` | `w3lib.html.HTML5_WHITESPACE` | ثابت |
| `دبليو3_هتمل_TYPE_تشيكينج` | `w3lib.html.TYPE_CHECKING` | ثابت |
| `دبليو3_ورل_TYPE_تشيكينج` | `w3lib.url.TYPE_CHECKING` | ثابت |
| `دبليو3_ورل_رفك3986_GEN_ديليمس` | `w3lib.url.RFC3986_GEN_DELIMS` | ثابت |
| `دبليو3_ورل_رفك3986_SUB_ديليمس` | `w3lib.url.RFC3986_SUB_DELIMS` | ثابت |
| `دبليو3_ورل_رفك3986_ريسيرفيد` | `w3lib.url.RFC3986_RESERVED` | ثابت |
| `دبليو3_ورل_رفك3986_وسيرينفو_SAFE_CHARS` | `w3lib.url.RFC3986_USERINFO_SAFE_CHARS` | ثابت |
| `دبليو3_ورل_رفك3986_ونريسيرفيد` | `w3lib.url.RFC3986_UNRESERVED` | ثابت |
| `دبليو3_ينكودينج_TYPE_تشيكينج` | `w3lib.encoding.TYPE_CHECKING` | ثابت |
