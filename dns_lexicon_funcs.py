"""مولّد تلقائياً — مكتبة dns_lexicon لـ APL.

مكتبة lexicon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lexicon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DNS_LEXICON_FUNCS = {
    "ليكسيكون_إعداد_إعداد_ريسولفير": "lexicon.config.ConfigResolver",
    "ليكسيكون_إعداد_إعداد_ريسولفير_أضف_إعداد_ساورك": "lexicon.config.ConfigResolver.add_config_source",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ريسولف": "lexicon.config.ConfigResolver.resolve",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_إعداد_دير": "lexicon.config.ConfigResolver.with_config_dir",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_إعداد_ساورك": "lexicon.config.ConfigResolver.with_config_source",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_إعداد_ملف": "lexicon.config.ConfigResolver.with_config_file",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_ارجس": "lexicon.config.ConfigResolver.with_args",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_بروفيدير_إعداد_ملف": "lexicon.config.ConfigResolver.with_provider_config_file",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_قاموس": "lexicon.config.ConfigResolver.with_dict",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_ليجاسي_قاموس": "lexicon.config.ConfigResolver.with_legacy_dict",
    "ليكسيكون_إعداد_إعداد_ريسولفير_ويث_ينف": "lexicon.config.ConfigResolver.with_env",
    "ليكسيكون_إعداد_إعداد_ساورك": "lexicon.config.ConfigSource",
    "ليكسيكون_إعداد_إعداد_ساورك_ريسولف": "lexicon.config.ConfigSource.resolve",
    "ليكسيكون_إعداد_ارجس_إعداد_ساورك": "lexicon.config.ArgsConfigSource",
    "ليكسيكون_إعداد_ارجس_إعداد_ساورك_ريسولف": "lexicon.config.ArgsConfigSource.resolve",
    "ليكسيكون_إعداد_بروفيدير_ملف_إعداد_ساورك": "lexicon.config.ProviderFileConfigSource",
    "ليكسيكون_إعداد_قاموس_إعداد_ساورك": "lexicon.config.DictConfigSource",
    "ليكسيكون_إعداد_قاموس_إعداد_ساورك_ريسولف": "lexicon.config.DictConfigSource.resolve",
    "ليكسيكون_إعداد_ليجاسي_إعداد_ريسولفير": "lexicon.config.legacy_config_resolver",
    "ليكسيكون_إعداد_ليجاسي_قاموس_إعداد_ساورك": "lexicon.config.LegacyDictConfigSource",
    "ليكسيكون_إعداد_ملف_إعداد_ساورك": "lexicon.config.FileConfigSource",
    "ليكسيكون_إعداد_ينفيرونمينت_إعداد_ساورك": "lexicon.config.EnvironmentConfigSource",
    "ليكسيكون_إعداد_ينفيرونمينت_إعداد_ساورك_ريسولف": "lexicon.config.EnvironmentConfigSource.resolve",
    "ليكسيكون_ديبريكاتيد_مودول": "lexicon.DeprecatedModule",
    "ليكسيكون_كلينت_كلينت": "lexicon.client.Client",
    "ليكسيكون_كلينت_كلينت_يكسيكوت": "lexicon.client.Client.execute",
    "ليكسيكون_يكسيبتيونس_اوثينتيكاتيون_خطأ": "lexicon.exceptions.AuthenticationError",
    "ليكسيكون_يكسيبتيونس_بروفيدير_نوت_افيلابل_خطأ": "lexicon.exceptions.ProviderNotAvailableError",
    "ليكسيكون_يكسيبتيونس_ليكسيكون_خطأ": "lexicon.exceptions.LexiconError",
    "ليكسيكون_ينتيرفاسيس_بروفيدير": "lexicon.interfaces.Provider",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_إنشاء_ريكورد": "lexicon.interfaces.Provider.create_record",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_احذف_ريكورد": "lexicon.interfaces.Provider.delete_record",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_اوثينتيكات": "lexicon.interfaces.Provider.authenticate",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_جلب_ناميسيرفيرس": "lexicon.interfaces.Provider.get_nameservers",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_حدّث_ريكورد": "lexicon.interfaces.Provider.update_record",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_صفّي_ريكويريد_يكستراس": "lexicon.interfaces.Provider.filter_required_extras",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_قائمة_ريكوردس": "lexicon.interfaces.Provider.list_records",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_كلينوب": "lexicon.interfaces.Provider.cleanup",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_كونفيجور_بارسير": "lexicon.interfaces.Provider.configure_parser",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_ميسينج_يكستراس_خطأ": "lexicon.interfaces.Provider.missing_extras_error",
    "ليكسيكون_ينتيرفاسيس_بروفيدير_ميسينج_يكستراس_وارنينج": "lexicon.interfaces.Provider.missing_extras_warning",
}

DNS_LEXICON_CONSTS = {
}

IMPORT_MODULES = ['lexicon', 'lexicon.client', 'lexicon.config', 'lexicon.exceptions', 'lexicon.interfaces']
IMPORT_CHECK = r"(?<![\w.])(?:lexicon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DNS_LEXICON_HELP = [
    "# dns_lexicon - مكتبة lexicon للغة APL",
]

_DNS_LEXICON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dns_lexicon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DNS_LEXICON_CONSTS:
        return DNS_LEXICON_CONSTS[word]
    if word in DNS_LEXICON_FUNCS:
        return DNS_LEXICON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DNS_LEXICON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DNS_LEXICON_TOKEN.sub(_dns_lexicon_replace, text)
