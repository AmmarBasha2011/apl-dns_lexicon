Last updated: 2026-12-08

# مكتبة dns_lexicon للغة APL

مكتبة lexicon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lexicon`.

## التثبيت

```
عمار مكتبة تحميل dns_lexicon
```

أو من داخل مشروعك:

```apl
استورد lexicon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lexicon`، فلازم تكون متسطبة:

```
pip install dns-lexicon
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليكسيكون_إعداد_إعداد_ريسولفير` | `lexicon.config.ConfigResolver` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_أضف_إعداد_ساورك` | `lexicon.config.ConfigResolver.add_config_source` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ريسولف` | `lexicon.config.ConfigResolver.resolve` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_إعداد_دير` | `lexicon.config.ConfigResolver.with_config_dir` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_إعداد_ساورك` | `lexicon.config.ConfigResolver.with_config_source` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_إعداد_ملف` | `lexicon.config.ConfigResolver.with_config_file` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_ارجس` | `lexicon.config.ConfigResolver.with_args` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_بروفيدير_إعداد_ملف` | `lexicon.config.ConfigResolver.with_provider_config_file` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_قاموس` | `lexicon.config.ConfigResolver.with_dict` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_ليجاسي_قاموس` | `lexicon.config.ConfigResolver.with_legacy_dict` | دالة |
| `ليكسيكون_إعداد_إعداد_ريسولفير_ويث_ينف` | `lexicon.config.ConfigResolver.with_env` | دالة |
| `ليكسيكون_إعداد_إعداد_ساورك` | `lexicon.config.ConfigSource` | دالة |
| `ليكسيكون_إعداد_إعداد_ساورك_ريسولف` | `lexicon.config.ConfigSource.resolve` | دالة |
| `ليكسيكون_إعداد_ارجس_إعداد_ساورك` | `lexicon.config.ArgsConfigSource` | دالة |
| `ليكسيكون_إعداد_ارجس_إعداد_ساورك_ريسولف` | `lexicon.config.ArgsConfigSource.resolve` | دالة |
| `ليكسيكون_إعداد_بروفيدير_ملف_إعداد_ساورك` | `lexicon.config.ProviderFileConfigSource` | دالة |
| `ليكسيكون_إعداد_قاموس_إعداد_ساورك` | `lexicon.config.DictConfigSource` | دالة |
| `ليكسيكون_إعداد_قاموس_إعداد_ساورك_ريسولف` | `lexicon.config.DictConfigSource.resolve` | دالة |
| `ليكسيكون_إعداد_ليجاسي_إعداد_ريسولفير` | `lexicon.config.legacy_config_resolver` | دالة |
| `ليكسيكون_إعداد_ليجاسي_قاموس_إعداد_ساورك` | `lexicon.config.LegacyDictConfigSource` | دالة |
| `ليكسيكون_إعداد_ملف_إعداد_ساورك` | `lexicon.config.FileConfigSource` | دالة |
| `ليكسيكون_إعداد_ينفيرونمينت_إعداد_ساورك` | `lexicon.config.EnvironmentConfigSource` | دالة |
| `ليكسيكون_إعداد_ينفيرونمينت_إعداد_ساورك_ريسولف` | `lexicon.config.EnvironmentConfigSource.resolve` | دالة |
| `ليكسيكون_ديبريكاتيد_مودول` | `lexicon.DeprecatedModule` | دالة |
| `ليكسيكون_كلينت_كلينت` | `lexicon.client.Client` | دالة |
| `ليكسيكون_كلينت_كلينت_يكسيكوت` | `lexicon.client.Client.execute` | دالة |
| `ليكسيكون_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `lexicon.exceptions.AuthenticationError` | دالة |
| `ليكسيكون_يكسيبتيونس_بروفيدير_نوت_افيلابل_خطأ` | `lexicon.exceptions.ProviderNotAvailableError` | دالة |
| `ليكسيكون_يكسيبتيونس_ليكسيكون_خطأ` | `lexicon.exceptions.LexiconError` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير` | `lexicon.interfaces.Provider` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_إنشاء_ريكورد` | `lexicon.interfaces.Provider.create_record` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_احذف_ريكورد` | `lexicon.interfaces.Provider.delete_record` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_اوثينتيكات` | `lexicon.interfaces.Provider.authenticate` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_جلب_ناميسيرفيرس` | `lexicon.interfaces.Provider.get_nameservers` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_حدّث_ريكورد` | `lexicon.interfaces.Provider.update_record` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_صفّي_ريكويريد_يكستراس` | `lexicon.interfaces.Provider.filter_required_extras` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_قائمة_ريكوردس` | `lexicon.interfaces.Provider.list_records` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_كلينوب` | `lexicon.interfaces.Provider.cleanup` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_كونفيجور_بارسير` | `lexicon.interfaces.Provider.configure_parser` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_ميسينج_يكستراس_خطأ` | `lexicon.interfaces.Provider.missing_extras_error` | دالة |
| `ليكسيكون_ينتيرفاسيس_بروفيدير_ميسينج_يكستراس_وارنينج` | `lexicon.interfaces.Provider.missing_extras_warning` | دالة |
