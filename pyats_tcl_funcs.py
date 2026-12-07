"""مولّد تلقائياً — مكتبة pyats_tcl لـ APL.

مكتبة pyats للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyats، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYATS_TCL_FUNCS = {
    "بياتس_ايريبورت_تسجيل_نمط": "pyats.aereport.LoggingMode",
    "بياتس_ايريبورت_كلينت_AE_كلينت": "pyats.aereport.client.AEClient",
    "بياتس_ايريبورت_كلينت_AE_كلينت_إنشاء_فروم_كلي": "pyats.aereport.client.AEClient.create_from_cli",
    "بياتس_ايريبورت_كلينت_AE_كلينت_ديسابل_فوركيد": "pyats.aereport.client.AEClient.disable_forked",
    "بياتس_ايريبورت_كلينت_AE_كلينت_فوركيد": "pyats.aereport.client.AEClient.forked",
    "بياتس_ايريبورت_كلينت_AE_كلينت_كونيكت": "pyats.aereport.client.AEClient.connect",
    "بياتس_ايريبورت_كلينت_AE_كلينت_ينابل_فوركيد": "pyats.aereport.client.AEClient.enable_forked",
    "بياتس_ايريبورت_وتيلس_ارجسفاليداتور_ارجس_فاليداتور": "pyats.aereport.utils.argsvalidator.ArgsValidator",
    "بياتس_ايريبورت_وتيلس_ارجسفاليداتور_ارجس_فاليداتور_فاليدات": "pyats.aereport.utils.argsvalidator.ArgsValidator.validate",
    "بياتس_ايريبورت_وتيلس_برينت_بلوك": "pyats.aereport.utils.print_block",
    "بياتس_ايريبورت_وتيلس_جلب_بيد": "pyats.aereport.utils.get_ppid",
    "بياتس_ايريبورت_وتيلس_جلب_ملف_اسم": "pyats.aereport.utils.get_file_name",
    "بياتس_ايريبورت_وتيلس_جلب_ملف_حجم": "pyats.aereport.utils.get_file_size",
    "بياتس_ايريبورت_وتيلس_فورمات_فرق_زمني": "pyats.aereport.utils.format_timedelta",
    "بياتس_ايريبورت_وتيلس_فورمات_وقت_بورتيون": "pyats.aereport.utils.format_time_portion",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_AE_ريبورت_خطأ": "pyats.aereport.exceptions.aereport_errors.AEReportError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_تيستسكريبت_نوت_فاوند": "pyats.aereport.exceptions.aereport_errors.TestscriptNotFound",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_تيستكاس_نوت_فاوند": "pyats.aereport.exceptions.aereport_errors.TestcaseNotFound",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_سوب_تيست_نوت_فاوند": "pyats.aereport.exceptions.aereport_errors.SubTestNotFound",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_سيرفير_نوت_ستارتيد": "pyats.aereport.exceptions.aereport_errors.ServerNotStarted",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_نو_كونيكتيون_خطأ": "pyats.aereport.exceptions.aereport_errors.NoConnectionError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_PID_خطأ": "pyats.aereport.exceptions.aereport_errors.UnknownPIDError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_بارينت_PID_خطأ": "pyats.aereport.exceptions.aereport_errors.UnknownParentPIDError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_بارينت_كلينت_خطأ": "pyats.aereport.exceptions.aereport_errors.UnknownParentClientError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_كلينت_خطأ": "pyats.aereport.exceptions.aereport_errors.UnknownClientError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ينفاليد_خيار_خطأ": "pyats.aereport.exceptions.aereport_errors.InvalidOptionError",
    "بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ينفاليد_وبيراتيون_خطأ": "pyats.aereport.exceptions.aereport_errors.InvalidOperationError",
    "بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_قاموس_ميسينج_مانداتوري_مفتاح_خطأ": "pyats.aereport.exceptions.utils_errors.DictMissingMandatoryKeyError",
    "بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_قاموس_ينفاليد_مفتاح_خطأ": "pyats.aereport.exceptions.utils_errors.DictInvalidKeyError",
    "بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_ميسينج_ارج_خطأ": "pyats.aereport.exceptions.utils_errors.MissingArgError",
    "بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_نص_ينفاليد_خيار_خطأ": "pyats.aereport.exceptions.utils_errors.StrInvalidOptionError",
    "بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_نوع_ميسماتش_خطأ": "pyats.aereport.exceptions.utils_errors.TypeMismatchError",
    "بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_ينفاليد_ارجومينت_خطأ": "pyats.aereport.exceptions.utils_errors.InvalidArgumentError",
    "بياتس_داتاستروكتوريس_اترديكت_اتر_قاموس": "pyats.datastructures.attrdict.AttrDict",
    "بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس": "pyats.datastructures.attrdict.NestedAttrDict",
    "بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_اسحب": "pyats.datastructures.attrdict.NestedAttrDict.pop",
    "بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_جلب": "pyats.datastructures.attrdict.NestedAttrDict.get",
    "بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_حدّث": "pyats.datastructures.attrdict.NestedAttrDict.update",
    "بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_ضبط_افتراضي": "pyats.datastructures.attrdict.NestedAttrDict.setdefault",
    "بياتس_داتاستروكتوريس_ترينود_تري_نود": "pyats.datastructures.treenode.TreeNode",
    "بياتس_داتاستروكتوريس_ترينود_تري_نود_أضف_تشيلد": "pyats.datastructures.treenode.TreeNode.add_child",
    "بياتس_داتاستروكتوريس_فاكتوري_ميتا_كلاس_فاكتوري": "pyats.datastructures.factory.MetaClassFactory",
    "بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون": "pyats.datastructures.configuration.Configuration",
    "بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_انسخ": "pyats.datastructures.configuration.Configuration.copy",
    "بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_حمّل_كفجس": "pyats.datastructures.configuration.Configuration.load_cfgs",
    "بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_حمّل_ياملس": "pyats.datastructures.configuration.Configuration.load_yamls",
    "بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_حمّل_ينتريبوينت": "pyats.datastructures.configuration.Configuration.load_entrypoint",
    "بياتس_داتاستروكتوريس_لوجيك_أساس_لوجيك": "pyats.datastructures.logic.BaseLogic",
    "بياتس_داتاستروكتوريس_لوجيك_اند": "pyats.datastructures.logic.And",
    "بياتس_داتاستروكتوريس_لوجيك_نوت": "pyats.datastructures.logic.Not",
    "بياتس_داتاستروكتوريس_لوجيك_ور": "pyats.datastructures.logic.Or",
    "بياتس_داتاستروكتوريس_ليستديكت_فهرس_ماركير": "pyats.datastructures.listdict.IndexMarker",
    "بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس": "pyats.datastructures.listdict.ListDict",
    "بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_أدرج": "pyats.datastructures.listdict.ListDict.insert",
    "بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_ألحق": "pyats.datastructures.listdict.ListDict.append",
    "بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_ريكونستروكت": "pyats.datastructures.listdict.ListDict.reconstruct",
    "بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_مدّد": "pyats.datastructures.listdict.ListDict.extend",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس": "pyats.datastructures.orderabledict.OrderableDict",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_أدرج": "pyats.datastructures.orderabledict.OrderableDict.insert",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_امسح": "pyats.datastructures.orderabledict.OrderableDict.clear",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_انسخ": "pyats.datastructures.orderabledict.OrderableDict.copy",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_حدّث": "pyats.datastructures.orderabledict.OrderableDict.update",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_عناصر": "pyats.datastructures.orderabledict.OrderableDict.items",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_فرومكيس": "pyats.datastructures.orderabledict.OrderableDict.fromkeys",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_قيم": "pyats.datastructures.orderabledict.OrderableDict.values",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_مفاتيح": "pyats.datastructures.orderabledict.OrderableDict.keys",
    "بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_موف": "pyats.datastructures.orderabledict.OrderableDict.move",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة": "pyats.datastructures.weaklist.WeakList",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_أدرج": "pyats.datastructures.weaklist.WeakList.insert",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_ألحق": "pyats.datastructures.weaklist.WeakList.append",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_احذف": "pyats.datastructures.weaklist.WeakList.remove",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_اسحب": "pyats.datastructures.weaklist.WeakList.pop",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_رتّب": "pyats.datastructures.weaklist.WeakList.sort",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_عدد": "pyats.datastructures.weaklist.WeakList.count",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_فهرس": "pyats.datastructures.weaklist.WeakList.index",
    "بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_مدّد": "pyats.datastructures.weaklist.WeakList.extend",
    "بياتس_وتيلس_بارسير_ارجس_بروباجاتيون_بارسير": "pyats.utils.parser.ArgsPropagationParser",
    "بياتس_وتيلس_بارسير_ارجس_بروباجاتيون_بارسير_بارس_ارجس": "pyats.utils.parser.ArgsPropagationParser.parse_args",
    "بياتس_وتيلس_بارسير_بي_ATS_هيلب_فورماتير": "pyats.utils.parser.pyATS_HelpFormatter",
    "بياتس_وتيلس_سترينجس_فورك_لوير_نص": "pyats.utils.strings.force_lower_str",
    "بياتس_وتيلس_سترينجس_فورك_وبير_نص": "pyats.utils.strings.force_upper_str",
    "بياتس_وتيلس_سترينجس_نوع_جويسير": "pyats.utils.strings.TypeGuesser",
    "بياتس_وتيلس_سترينجس_نوع_جويسير_إلى_منطقي": "pyats.utils.strings.TypeGuesser.to_bool",
    "بياتس_وتيلس_سترينجس_نوع_جويسير_هل_صحيح": "pyats.utils.strings.TypeGuesser.is_int",
    "بياتس_وتيلس_سترينجس_نوع_جويسير_هل_عشري": "pyats.utils.strings.TypeGuesser.is_float",
    "بياتس_وتيلس_سترينجس_نوع_جويسير_هل_لاشيء": "pyats.utils.strings.TypeGuesser.is_none",
    "بياتس_وتيلس_سترينجس_نوع_جويسير_هل_منطقي": "pyats.utils.strings.TypeGuesser.is_bool",
    "بياتس_وتيلس_سترينجس_نوع_جويسير_هل_نوع": "pyats.utils.strings.TypeGuesser.is_type",
    "بياتس_وتيلس_وبجيكتس_R": "pyats.utils.objects.R",
    "بياتس_وتيلس_وبجيكتس_جد": "pyats.utils.objects.Find",
    "بياتس_وتيلس_وبجيكتس_جد_جد": "pyats.utils.objects.Find.find",
    "بياتس_وتيلس_وبجيكتس_جد_ريسيت_مفاتيح": "pyats.utils.objects.Find.reset_keys",
    "بياتس_وتيلس_وبجيكتس_جمّع_مفاتيح": "pyats.utils.objects.GroupKeys",
    "بياتس_وتيلس_وبجيكتس_جمّع_مفاتيح_جمّع_مفاتيح": "pyats.utils.objects.GroupKeys.group_keys",
    "بياتس_وتيلس_وبجيكتس_نوت": "pyats.utils.objects.Not",
    "بياتس_وتيلس_وبجيكتس_نوت_يكسيستس": "pyats.utils.objects.NotExists",
    "بياتس_وتيلس_وبجيكتس_وبيراتور": "pyats.utils.objects.Operator",
    "بياتس_وتيلس_وبجيكتس_وبيراتور_طابق": "pyats.utils.objects.Operator.match",
    "بياتس_وتيلس_وبجيكتس_يحتوي": "pyats.utils.objects.Contains",
    "بياتس_وتيلس_يمبورت_وتيلس_فليكس_فليكس_يمبورتير": "pyats.utils.import_utils.flex.FlexImporter",
    "بياتس_وتيلس_يمبورت_وتيلس_فليكس_فليكس_يمبورتير_حمّل": "pyats.utils.import_utils.flex.FlexImporter.load",
    "بياتس_وتيلس_يمبورت_وتيلس_فليكس_فليكس_يمبورتير_حمّل_مودول_فروم_ملف": "pyats.utils.import_utils.flex.FlexImporter.load_module_from_file",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_لودير": "pyats.utils.import_utils.legacy.LegacyLoader",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_لودير_إنشاء_مودول": "pyats.utils.import_utils.legacy.LegacyLoader.create_module",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_لودير_يكسيك_مودول": "pyats.utils.import_utils.legacy.LegacyLoader.exec_module",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير": "pyats.utils.import_utils.legacy.LegacyImporter",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_اعكس_ترانسلات": "pyats.utils.import_utils.legacy.LegacyImporter.reverse_translate",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ترانسلات": "pyats.utils.import_utils.legacy.LegacyImporter.translate",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_جد_سبيك": "pyats.utils.import_utils.legacy.LegacyImporter.find_spec",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ريجيستير": "pyats.utils.import_utils.legacy.LegacyImporter.register",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ينستال": "pyats.utils.import_utils.legacy.LegacyImporter.install",
    "بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ينفاليدات_كاتشيس": "pyats.utils.import_utils.legacy.LegacyImporter.invalidate_caches",
}

PYATS_TCL_CONSTS = {
    "بياتس_وتيلس_بارسير_ONE_OR_MORE": "pyats.utils.parser.ONE_OR_MORE",
    "بياتس_وتيلس_بارسير_ZERO_OR_MORE": "pyats.utils.parser.ZERO_OR_MORE",
    "بياتس_وتيلس_بارسير_بارسير": "pyats.utils.parser.PARSER",
    "بياتس_وتيلس_بارسير_ريميندير": "pyats.utils.parser.REMAINDER",
    "بياتس_وتيلس_بارسير_سوبريس": "pyats.utils.parser.SUPPRESS",
    "بياتس_وتيلس_بارسير_وبتيونال": "pyats.utils.parser.OPTIONAL",
}

IMPORT_MODULES = ['pyats', 'pyats.aereport', 'pyats.aereport.client', 'pyats.aereport.exceptions.aereport_errors', 'pyats.aereport.exceptions.utils_errors', 'pyats.aereport.utils', 'pyats.aereport.utils.argsvalidator', 'pyats.datastructures.attrdict', 'pyats.datastructures.classproperty', 'pyats.datastructures.configuration', 'pyats.datastructures.factory', 'pyats.datastructures.listdict', 'pyats.datastructures.logic', 'pyats.datastructures.orderabledict', 'pyats.datastructures.treenode', 'pyats.datastructures.weaklist', 'pyats.utils.import_utils.flex', 'pyats.utils.import_utils.legacy', 'pyats.utils.objects', 'pyats.utils.parser', 'pyats.utils.strings']
IMPORT_CHECK = r"(?<![\w.])(?:pyats)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYATS_TCL_HELP = [
    "# pyats_tcl - مكتبة pyats للغة APL",
]

_PYATS_TCL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyats_tcl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYATS_TCL_CONSTS:
        return PYATS_TCL_CONSTS[word]
    if word in PYATS_TCL_FUNCS:
        return PYATS_TCL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYATS_TCL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYATS_TCL_TOKEN.sub(_pyats_tcl_replace, text)
