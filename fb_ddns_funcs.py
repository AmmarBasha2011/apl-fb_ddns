"""مولّد تلقائياً — مكتبة fb_ddns لـ APL.

مكتبة fb_ddns للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fb_ddns، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FB_DDNS_FUNCS = {
    "مكتبة_إعداد_دنس_كونفيجوراتيون": "fb_ddns.config.DdnsConfiguration",
    "مكتبة_إعداد_دنس_كونفيجوراتيون_اس_قاموس": "fb_ddns.config.DdnsConfiguration.as_dict",
    "مكتبة_إعداد_دنس_كونفيجوراتيون_يفال_سيكتيون": "fb_ddns.config.DdnsConfiguration.eval_section",
    "مكتبة_إعداد_دنس_كونفيجوراتيون_ينيت_افتراضي_لوجدير": "fb_ddns.config.DdnsConfiguration.init_default_logdir",
    "مكتبة_إعداد_دنس_كونفيجوراتيون_ينيت_افتراضي_وركينج_دير": "fb_ddns.config.DdnsConfiguration.init_default_working_dir",
    "مكتبة_اب_أساس_دنس_ابليكاتيون": "fb_ddns.app.BaseDdnsApplication",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_اس_قاموس": "fb_ddns.app.BaseDdnsApplication.as_dict",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_اكتب_يب_ذاكرة_مؤقتة": "fb_ddns.app.BaseDdnsApplication.write_ip_cache",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_اكتب_يبف_4_ذاكرة_مؤقتة": "fb_ddns.app.BaseDdnsApplication.write_ipv4_cache",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_اكتب_يبف_6_ذاكرة_مؤقتة": "fb_ddns.app.BaseDdnsApplication.write_ipv6_cache",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_بوست_ينيت": "fb_ddns.app.BaseDdnsApplication.post_init",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_بيرفورم_ريكويست": "fb_ddns.app.BaseDdnsApplication.perform_request",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_مكس_من_زون": "fb_ddns.app.BaseDdnsApplication.get_mx_of_zone",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_مي_يبف": "fb_ddns.app.BaseDdnsApplication.get_my_ipv",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_نس_من_زون": "fb_ddns.app.BaseDdnsApplication.get_ns_of_zone",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_يب_ذاكرة_مؤقتة": "fb_ddns.app.BaseDdnsApplication.get_ip_cache",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_يبف_4_ذاكرة_مؤقتة": "fb_ddns.app.BaseDdnsApplication.get_ipv4_cache",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_يبف_6_ذاكرة_مؤقتة": "fb_ddns.app.BaseDdnsApplication.get_ipv6_cache",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_ريسولف_ادريس": "fb_ddns.app.BaseDdnsApplication.resolve_address",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_فيريفي_وركينج_دير": "fb_ddns.app.BaseDdnsApplication.verify_working_dir",
    "مكتبة_اب_أساس_دنس_ابليكاتيون_ينيت_ارج_بارسير": "fb_ddns.app.BaseDdnsApplication.init_arg_parser",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون": "fb_ddns.update_ddns.UpdateDdnsApplication",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_بر_شغّل": "fb_ddns.update_ddns.UpdateDdnsApplication.pre_run",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_بوست_ينيت": "fb_ddns.update_ddns.UpdateDdnsApplication.post_init",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_بيرفورم_ارج_بارسير_لات": "fb_ddns.update_ddns.UpdateDdnsApplication.perform_arg_parser_late",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_تشيك_فور_حدّث_دومين": "fb_ddns.update_ddns.UpdateDdnsApplication.check_for_update_domain",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_جلب_آخر_حدّث": "fb_ddns.update_ddns.UpdateDdnsApplication.get_last_update",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_جلب_كورينت_ادريسيس": "fb_ddns.update_ddns.UpdateDdnsApplication.get_current_addresses",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_حدّث_دومين": "fb_ddns.update_ddns.UpdateDdnsApplication.update_domain",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_حدّث_كل": "fb_ddns.update_ddns.UpdateDdnsApplication.update_all",
    "مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_ينيت_ارج_بارسير": "fb_ddns.update_ddns.UpdateDdnsApplication.init_arg_parser",
    "مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس": "fb_ddns.update_ddns.UpdateDdnsStatus",
    "مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_اس_قاموس": "fb_ddns.update_ddns.UpdateDdnsStatus.as_dict",
    "مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_اقرأ_ستاتوس": "fb_ddns.update_ddns.UpdateDdnsStatus.read_status",
    "مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_اكتب_ستاتوس": "fb_ddns.update_ddns.UpdateDdnsStatus.write_status",
    "مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_تشيك_ستاتوسفيل": "fb_ddns.update_ddns.UpdateDdnsStatus.check_statusfile",
    "مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_تشيك_وركدير": "fb_ddns.update_ddns.UpdateDdnsStatus.check_workdir",
    "مكتبة_حدّث_دنس_مين": "fb_ddns.update_ddns.main",
    "مكتبة_كسلات_فورمات_قائمة": "fb_ddns.xlate.format_list",
    "مكتبة_ميب_مي_يب_ابليكاتيون": "fb_ddns.myip.MyIpApplication",
    "مكتبة_ميب_مي_يب_ابليكاتيون_اس_قاموس": "fb_ddns.myip.MyIpApplication.as_dict",
    "مكتبة_ميب_مي_يب_ابليكاتيون_برينت_مي_يبف": "fb_ddns.myip.MyIpApplication.print_my_ipv",
    "مكتبة_ميب_مي_يب_ابليكاتيون_بوست_ينيت": "fb_ddns.myip.MyIpApplication.post_init",
    "مكتبة_ميب_مي_يب_ابليكاتيون_بيرفورم_ارج_بارسير": "fb_ddns.myip.MyIpApplication.perform_arg_parser",
    "مكتبة_ميب_مي_يب_ابليكاتيون_ينيت_ارج_بارسير": "fb_ddns.myip.MyIpApplication.init_arg_parser",
    "مكتبة_ميب_مين": "fb_ddns.myip.main",
    "مكتبة_يرورس_دنس_إعداد_خطأ": "fb_ddns.errors.DdnsConfigError",
    "مكتبة_يرورس_دنس_اب_خطأ": "fb_ddns.errors.DdnsAppError",
    "مكتبة_يرورس_دنس_ريكويست_خطأ": "fb_ddns.errors.DdnsRequestError",
    "مكتبة_يرورس_ورك_دير_اكسيس_خطأ": "fb_ddns.errors.WorkDirAccessError",
    "مكتبة_يرورس_ورك_دير_خطأ": "fb_ddns.errors.WorkDirError",
    "مكتبة_يرورس_ورك_دير_نوت_دير_خطأ": "fb_ddns.errors.WorkDirNotDirError",
    "مكتبة_يرورس_ورك_دير_نوت_يكسيستس_خطأ": "fb_ddns.errors.WorkDirNotExistsError",
    "مكتبة_يرورس_ينفاليد_حدّث_ستاتوس_ملف_خطأ": "fb_ddns.errors.InvalidUpdateStatusFileError",
}

FB_DDNS_CONSTS = {
    "مكتبة_DDNS_CFG_باسينام": "fb_ddns.DDNS_CFG_BASENAME",
    "مكتبة_MAX_مهلة": "fb_ddns.MAX_TIMEOUT",
    "مكتبة_إعداد_افتراضي_ينكودينج": "fb_ddns.config.DEFAULT_ENCODING",
    "مكتبة_اب_HAS_DNS_مودول": "fb_ddns.app.HAS_DNS_MODULE",
    "مكتبة_اب_جلوبال_فيرسيون": "fb_ddns.app.GLOBAL_VERSION",
    "مكتبة_حدّث_دنس_جلوبال_فيرسيون": "fb_ddns.update_ddns.GLOBAL_VERSION",
    "مكتبة_كسلات_افتراضي_لغة": "fb_ddns.xlate.DEFAULT_LOCALE",
    "مكتبة_كسلات_افتراضي_لغة_DEF": "fb_ddns.xlate.DEFAULT_LOCALE_DEF",
    "مكتبة_كسلات_دومين": "fb_ddns.xlate.DOMAIN",
    "مكتبة_كسلات_سوبورتيد_LANGS": "fb_ddns.xlate.SUPPORTED_LANGS",
    "مكتبة_كسلات_لغة_DIR": "fb_ddns.xlate.LOCALE_DIR",
    "مكتبة_ميب_جلوبال_فيرسيون": "fb_ddns.myip.GLOBAL_VERSION",
}

IMPORT_MODULES = ['fb_ddns', 'fb_ddns.app', 'fb_ddns.config', 'fb_ddns.errors', 'fb_ddns.myip', 'fb_ddns.update_ddns', 'fb_ddns.xlate']
IMPORT_CHECK = r"(?<![\w.])(?:fb_ddns)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FB_DDNS_HELP = [
    "# fb_ddns - مكتبة fb_ddns للغة APL",
]

_FB_DDNS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fb_ddns_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FB_DDNS_CONSTS:
        return FB_DDNS_CONSTS[word]
    if word in FB_DDNS_FUNCS:
        return FB_DDNS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FB_DDNS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FB_DDNS_TOKEN.sub(_fb_ddns_replace, text)
