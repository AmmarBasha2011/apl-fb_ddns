# مكتبة fb_ddns للغة APL

مكتبة fb_ddns للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fb_ddns`.

## التثبيت

```
عمار مكتبة تحميل fb_ddns
```

أو من داخل مشروعك:

```apl
استورد fb_ddns
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fb_ddns`، فلازم تكون متسطبة:

```
pip install fb-ddns
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 54، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_دنس_كونفيجوراتيون` | `fb_ddns.config.DdnsConfiguration` | دالة |
| `مكتبة_إعداد_دنس_كونفيجوراتيون_اس_قاموس` | `fb_ddns.config.DdnsConfiguration.as_dict` | دالة |
| `مكتبة_إعداد_دنس_كونفيجوراتيون_يفال_سيكتيون` | `fb_ddns.config.DdnsConfiguration.eval_section` | دالة |
| `مكتبة_إعداد_دنس_كونفيجوراتيون_ينيت_افتراضي_لوجدير` | `fb_ddns.config.DdnsConfiguration.init_default_logdir` | دالة |
| `مكتبة_إعداد_دنس_كونفيجوراتيون_ينيت_افتراضي_وركينج_دير` | `fb_ddns.config.DdnsConfiguration.init_default_working_dir` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون` | `fb_ddns.app.BaseDdnsApplication` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_اس_قاموس` | `fb_ddns.app.BaseDdnsApplication.as_dict` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_اكتب_يب_ذاكرة_مؤقتة` | `fb_ddns.app.BaseDdnsApplication.write_ip_cache` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_اكتب_يبف_4_ذاكرة_مؤقتة` | `fb_ddns.app.BaseDdnsApplication.write_ipv4_cache` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_اكتب_يبف_6_ذاكرة_مؤقتة` | `fb_ddns.app.BaseDdnsApplication.write_ipv6_cache` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_بوست_ينيت` | `fb_ddns.app.BaseDdnsApplication.post_init` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_بيرفورم_ريكويست` | `fb_ddns.app.BaseDdnsApplication.perform_request` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_مكس_من_زون` | `fb_ddns.app.BaseDdnsApplication.get_mx_of_zone` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_مي_يبف` | `fb_ddns.app.BaseDdnsApplication.get_my_ipv` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_نس_من_زون` | `fb_ddns.app.BaseDdnsApplication.get_ns_of_zone` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_يب_ذاكرة_مؤقتة` | `fb_ddns.app.BaseDdnsApplication.get_ip_cache` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_يبف_4_ذاكرة_مؤقتة` | `fb_ddns.app.BaseDdnsApplication.get_ipv4_cache` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_جلب_يبف_6_ذاكرة_مؤقتة` | `fb_ddns.app.BaseDdnsApplication.get_ipv6_cache` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_ريسولف_ادريس` | `fb_ddns.app.BaseDdnsApplication.resolve_address` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_فيريفي_وركينج_دير` | `fb_ddns.app.BaseDdnsApplication.verify_working_dir` | دالة |
| `مكتبة_اب_أساس_دنس_ابليكاتيون_ينيت_ارج_بارسير` | `fb_ddns.app.BaseDdnsApplication.init_arg_parser` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون` | `fb_ddns.update_ddns.UpdateDdnsApplication` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_بر_شغّل` | `fb_ddns.update_ddns.UpdateDdnsApplication.pre_run` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_بوست_ينيت` | `fb_ddns.update_ddns.UpdateDdnsApplication.post_init` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_بيرفورم_ارج_بارسير_لات` | `fb_ddns.update_ddns.UpdateDdnsApplication.perform_arg_parser_late` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_تشيك_فور_حدّث_دومين` | `fb_ddns.update_ddns.UpdateDdnsApplication.check_for_update_domain` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_جلب_آخر_حدّث` | `fb_ddns.update_ddns.UpdateDdnsApplication.get_last_update` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_جلب_كورينت_ادريسيس` | `fb_ddns.update_ddns.UpdateDdnsApplication.get_current_addresses` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_حدّث_دومين` | `fb_ddns.update_ddns.UpdateDdnsApplication.update_domain` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_حدّث_كل` | `fb_ddns.update_ddns.UpdateDdnsApplication.update_all` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ابليكاتيون_ينيت_ارج_بارسير` | `fb_ddns.update_ddns.UpdateDdnsApplication.init_arg_parser` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس` | `fb_ddns.update_ddns.UpdateDdnsStatus` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_اس_قاموس` | `fb_ddns.update_ddns.UpdateDdnsStatus.as_dict` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_اقرأ_ستاتوس` | `fb_ddns.update_ddns.UpdateDdnsStatus.read_status` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_اكتب_ستاتوس` | `fb_ddns.update_ddns.UpdateDdnsStatus.write_status` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_تشيك_ستاتوسفيل` | `fb_ddns.update_ddns.UpdateDdnsStatus.check_statusfile` | دالة |
| `مكتبة_حدّث_دنس_حدّث_دنس_ستاتوس_تشيك_وركدير` | `fb_ddns.update_ddns.UpdateDdnsStatus.check_workdir` | دالة |
| `مكتبة_حدّث_دنس_مين` | `fb_ddns.update_ddns.main` | دالة |
| `مكتبة_كسلات_فورمات_قائمة` | `fb_ddns.xlate.format_list` | دالة |
| `مكتبة_ميب_مي_يب_ابليكاتيون` | `fb_ddns.myip.MyIpApplication` | دالة |
| `مكتبة_ميب_مي_يب_ابليكاتيون_اس_قاموس` | `fb_ddns.myip.MyIpApplication.as_dict` | دالة |
| `مكتبة_ميب_مي_يب_ابليكاتيون_برينت_مي_يبف` | `fb_ddns.myip.MyIpApplication.print_my_ipv` | دالة |
| `مكتبة_ميب_مي_يب_ابليكاتيون_بوست_ينيت` | `fb_ddns.myip.MyIpApplication.post_init` | دالة |
| `مكتبة_ميب_مي_يب_ابليكاتيون_بيرفورم_ارج_بارسير` | `fb_ddns.myip.MyIpApplication.perform_arg_parser` | دالة |
| `مكتبة_ميب_مي_يب_ابليكاتيون_ينيت_ارج_بارسير` | `fb_ddns.myip.MyIpApplication.init_arg_parser` | دالة |
| `مكتبة_ميب_مين` | `fb_ddns.myip.main` | دالة |
| `مكتبة_يرورس_دنس_إعداد_خطأ` | `fb_ddns.errors.DdnsConfigError` | دالة |
| `مكتبة_يرورس_دنس_اب_خطأ` | `fb_ddns.errors.DdnsAppError` | دالة |
| `مكتبة_يرورس_دنس_ريكويست_خطأ` | `fb_ddns.errors.DdnsRequestError` | دالة |
| `مكتبة_يرورس_ورك_دير_اكسيس_خطأ` | `fb_ddns.errors.WorkDirAccessError` | دالة |
| `مكتبة_يرورس_ورك_دير_خطأ` | `fb_ddns.errors.WorkDirError` | دالة |
| `مكتبة_يرورس_ورك_دير_نوت_دير_خطأ` | `fb_ddns.errors.WorkDirNotDirError` | دالة |
| `مكتبة_يرورس_ورك_دير_نوت_يكسيستس_خطأ` | `fb_ddns.errors.WorkDirNotExistsError` | دالة |
| `مكتبة_يرورس_ينفاليد_حدّث_ستاتوس_ملف_خطأ` | `fb_ddns.errors.InvalidUpdateStatusFileError` | دالة |
| `مكتبة_DDNS_CFG_باسينام` | `fb_ddns.DDNS_CFG_BASENAME` | ثابت |
| `مكتبة_MAX_مهلة` | `fb_ddns.MAX_TIMEOUT` | ثابت |
| `مكتبة_إعداد_افتراضي_ينكودينج` | `fb_ddns.config.DEFAULT_ENCODING` | ثابت |
| `مكتبة_اب_HAS_DNS_مودول` | `fb_ddns.app.HAS_DNS_MODULE` | ثابت |
| `مكتبة_اب_جلوبال_فيرسيون` | `fb_ddns.app.GLOBAL_VERSION` | ثابت |
| `مكتبة_حدّث_دنس_جلوبال_فيرسيون` | `fb_ddns.update_ddns.GLOBAL_VERSION` | ثابت |
| `مكتبة_كسلات_افتراضي_لغة` | `fb_ddns.xlate.DEFAULT_LOCALE` | ثابت |
| `مكتبة_كسلات_افتراضي_لغة_DEF` | `fb_ddns.xlate.DEFAULT_LOCALE_DEF` | ثابت |
| `مكتبة_كسلات_دومين` | `fb_ddns.xlate.DOMAIN` | ثابت |
| `مكتبة_كسلات_سوبورتيد_LANGS` | `fb_ddns.xlate.SUPPORTED_LANGS` | ثابت |
| `مكتبة_كسلات_لغة_DIR` | `fb_ddns.xlate.LOCALE_DIR` | ثابت |
| `مكتبة_ميب_جلوبال_فيرسيون` | `fb_ddns.myip.GLOBAL_VERSION` | ثابت |
