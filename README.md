# مكتبة pyats_tcl للغة APL

مكتبة pyats للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyats`.

## التثبيت

```
عمار مكتبة تحميل pyats_tcl
```

أو من داخل مشروعك:

```apl
استورد pyats
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyats`، فلازم تكون متسطبة:

```
pip install pyats.tcl
```

## الكلمات اللي بتضيفها

**118 عنصراً عربياً** (الدوال: 112، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بياتس_ايريبورت_تسجيل_نمط` | `pyats.aereport.LoggingMode` | دالة |
| `بياتس_ايريبورت_كلينت_AE_كلينت` | `pyats.aereport.client.AEClient` | دالة |
| `بياتس_ايريبورت_كلينت_AE_كلينت_إنشاء_فروم_كلي` | `pyats.aereport.client.AEClient.create_from_cli` | دالة |
| `بياتس_ايريبورت_كلينت_AE_كلينت_ديسابل_فوركيد` | `pyats.aereport.client.AEClient.disable_forked` | دالة |
| `بياتس_ايريبورت_كلينت_AE_كلينت_فوركيد` | `pyats.aereport.client.AEClient.forked` | دالة |
| `بياتس_ايريبورت_كلينت_AE_كلينت_كونيكت` | `pyats.aereport.client.AEClient.connect` | دالة |
| `بياتس_ايريبورت_كلينت_AE_كلينت_ينابل_فوركيد` | `pyats.aereport.client.AEClient.enable_forked` | دالة |
| `بياتس_ايريبورت_وتيلس_ارجسفاليداتور_ارجس_فاليداتور` | `pyats.aereport.utils.argsvalidator.ArgsValidator` | دالة |
| `بياتس_ايريبورت_وتيلس_ارجسفاليداتور_ارجس_فاليداتور_فاليدات` | `pyats.aereport.utils.argsvalidator.ArgsValidator.validate` | دالة |
| `بياتس_ايريبورت_وتيلس_برينت_بلوك` | `pyats.aereport.utils.print_block` | دالة |
| `بياتس_ايريبورت_وتيلس_جلب_بيد` | `pyats.aereport.utils.get_ppid` | دالة |
| `بياتس_ايريبورت_وتيلس_جلب_ملف_اسم` | `pyats.aereport.utils.get_file_name` | دالة |
| `بياتس_ايريبورت_وتيلس_جلب_ملف_حجم` | `pyats.aereport.utils.get_file_size` | دالة |
| `بياتس_ايريبورت_وتيلس_فورمات_فرق_زمني` | `pyats.aereport.utils.format_timedelta` | دالة |
| `بياتس_ايريبورت_وتيلس_فورمات_وقت_بورتيون` | `pyats.aereport.utils.format_time_portion` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_AE_ريبورت_خطأ` | `pyats.aereport.exceptions.aereport_errors.AEReportError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_تيستسكريبت_نوت_فاوند` | `pyats.aereport.exceptions.aereport_errors.TestscriptNotFound` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_تيستكاس_نوت_فاوند` | `pyats.aereport.exceptions.aereport_errors.TestcaseNotFound` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_سوب_تيست_نوت_فاوند` | `pyats.aereport.exceptions.aereport_errors.SubTestNotFound` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_سيرفير_نوت_ستارتيد` | `pyats.aereport.exceptions.aereport_errors.ServerNotStarted` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_نو_كونيكتيون_خطأ` | `pyats.aereport.exceptions.aereport_errors.NoConnectionError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_PID_خطأ` | `pyats.aereport.exceptions.aereport_errors.UnknownPIDError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_بارينت_PID_خطأ` | `pyats.aereport.exceptions.aereport_errors.UnknownParentPIDError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_بارينت_كلينت_خطأ` | `pyats.aereport.exceptions.aereport_errors.UnknownParentClientError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ونكنون_كلينت_خطأ` | `pyats.aereport.exceptions.aereport_errors.UnknownClientError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ينفاليد_خيار_خطأ` | `pyats.aereport.exceptions.aereport_errors.InvalidOptionError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_ايريبورت_يرورس_ينفاليد_وبيراتيون_خطأ` | `pyats.aereport.exceptions.aereport_errors.InvalidOperationError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_قاموس_ميسينج_مانداتوري_مفتاح_خطأ` | `pyats.aereport.exceptions.utils_errors.DictMissingMandatoryKeyError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_قاموس_ينفاليد_مفتاح_خطأ` | `pyats.aereport.exceptions.utils_errors.DictInvalidKeyError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_ميسينج_ارج_خطأ` | `pyats.aereport.exceptions.utils_errors.MissingArgError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_نص_ينفاليد_خيار_خطأ` | `pyats.aereport.exceptions.utils_errors.StrInvalidOptionError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_نوع_ميسماتش_خطأ` | `pyats.aereport.exceptions.utils_errors.TypeMismatchError` | دالة |
| `بياتس_ايريبورت_يكسيبتيونس_وتيلس_يرورس_ينفاليد_ارجومينت_خطأ` | `pyats.aereport.exceptions.utils_errors.InvalidArgumentError` | دالة |
| `بياتس_داتاستروكتوريس_اترديكت_اتر_قاموس` | `pyats.datastructures.attrdict.AttrDict` | دالة |
| `بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس` | `pyats.datastructures.attrdict.NestedAttrDict` | دالة |
| `بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_اسحب` | `pyats.datastructures.attrdict.NestedAttrDict.pop` | دالة |
| `بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_جلب` | `pyats.datastructures.attrdict.NestedAttrDict.get` | دالة |
| `بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_حدّث` | `pyats.datastructures.attrdict.NestedAttrDict.update` | دالة |
| `بياتس_داتاستروكتوريس_اترديكت_نيستيد_اتر_قاموس_ضبط_افتراضي` | `pyats.datastructures.attrdict.NestedAttrDict.setdefault` | دالة |
| `بياتس_داتاستروكتوريس_ترينود_تري_نود` | `pyats.datastructures.treenode.TreeNode` | دالة |
| `بياتس_داتاستروكتوريس_ترينود_تري_نود_أضف_تشيلد` | `pyats.datastructures.treenode.TreeNode.add_child` | دالة |
| `بياتس_داتاستروكتوريس_فاكتوري_ميتا_كلاس_فاكتوري` | `pyats.datastructures.factory.MetaClassFactory` | دالة |
| `بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون` | `pyats.datastructures.configuration.Configuration` | دالة |
| `بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_انسخ` | `pyats.datastructures.configuration.Configuration.copy` | دالة |
| `بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_حمّل_كفجس` | `pyats.datastructures.configuration.Configuration.load_cfgs` | دالة |
| `بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_حمّل_ياملس` | `pyats.datastructures.configuration.Configuration.load_yamls` | دالة |
| `بياتس_داتاستروكتوريس_كونفيجوراتيون_كونفيجوراتيون_حمّل_ينتريبوينت` | `pyats.datastructures.configuration.Configuration.load_entrypoint` | دالة |
| `بياتس_داتاستروكتوريس_لوجيك_أساس_لوجيك` | `pyats.datastructures.logic.BaseLogic` | دالة |
| `بياتس_داتاستروكتوريس_لوجيك_اند` | `pyats.datastructures.logic.And` | دالة |
| `بياتس_داتاستروكتوريس_لوجيك_نوت` | `pyats.datastructures.logic.Not` | دالة |
| `بياتس_داتاستروكتوريس_لوجيك_ور` | `pyats.datastructures.logic.Or` | دالة |
| `بياتس_داتاستروكتوريس_ليستديكت_فهرس_ماركير` | `pyats.datastructures.listdict.IndexMarker` | دالة |
| `بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس` | `pyats.datastructures.listdict.ListDict` | دالة |
| `بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_أدرج` | `pyats.datastructures.listdict.ListDict.insert` | دالة |
| `بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_ألحق` | `pyats.datastructures.listdict.ListDict.append` | دالة |
| `بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_ريكونستروكت` | `pyats.datastructures.listdict.ListDict.reconstruct` | دالة |
| `بياتس_داتاستروكتوريس_ليستديكت_قائمة_قاموس_مدّد` | `pyats.datastructures.listdict.ListDict.extend` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس` | `pyats.datastructures.orderabledict.OrderableDict` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_أدرج` | `pyats.datastructures.orderabledict.OrderableDict.insert` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_امسح` | `pyats.datastructures.orderabledict.OrderableDict.clear` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_انسخ` | `pyats.datastructures.orderabledict.OrderableDict.copy` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_حدّث` | `pyats.datastructures.orderabledict.OrderableDict.update` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_عناصر` | `pyats.datastructures.orderabledict.OrderableDict.items` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_فرومكيس` | `pyats.datastructures.orderabledict.OrderableDict.fromkeys` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_قيم` | `pyats.datastructures.orderabledict.OrderableDict.values` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_مفاتيح` | `pyats.datastructures.orderabledict.OrderableDict.keys` | دالة |
| `بياتس_داتاستروكتوريس_ورديرابليديكت_ورديرابل_قاموس_موف` | `pyats.datastructures.orderabledict.OrderableDict.move` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة` | `pyats.datastructures.weaklist.WeakList` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_أدرج` | `pyats.datastructures.weaklist.WeakList.insert` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_ألحق` | `pyats.datastructures.weaklist.WeakList.append` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_احذف` | `pyats.datastructures.weaklist.WeakList.remove` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_اسحب` | `pyats.datastructures.weaklist.WeakList.pop` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_رتّب` | `pyats.datastructures.weaklist.WeakList.sort` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_عدد` | `pyats.datastructures.weaklist.WeakList.count` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_فهرس` | `pyats.datastructures.weaklist.WeakList.index` | دالة |
| `بياتس_داتاستروكتوريس_ويكليست_ضعيف_قائمة_مدّد` | `pyats.datastructures.weaklist.WeakList.extend` | دالة |
| `بياتس_وتيلس_بارسير_ارجس_بروباجاتيون_بارسير` | `pyats.utils.parser.ArgsPropagationParser` | دالة |
| `بياتس_وتيلس_بارسير_ارجس_بروباجاتيون_بارسير_بارس_ارجس` | `pyats.utils.parser.ArgsPropagationParser.parse_args` | دالة |
| `بياتس_وتيلس_بارسير_بي_ATS_هيلب_فورماتير` | `pyats.utils.parser.pyATS_HelpFormatter` | دالة |
| `بياتس_وتيلس_سترينجس_فورك_لوير_نص` | `pyats.utils.strings.force_lower_str` | دالة |
| `بياتس_وتيلس_سترينجس_فورك_وبير_نص` | `pyats.utils.strings.force_upper_str` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير` | `pyats.utils.strings.TypeGuesser` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير_إلى_منطقي` | `pyats.utils.strings.TypeGuesser.to_bool` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير_هل_صحيح` | `pyats.utils.strings.TypeGuesser.is_int` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير_هل_عشري` | `pyats.utils.strings.TypeGuesser.is_float` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير_هل_لاشيء` | `pyats.utils.strings.TypeGuesser.is_none` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير_هل_منطقي` | `pyats.utils.strings.TypeGuesser.is_bool` | دالة |
| `بياتس_وتيلس_سترينجس_نوع_جويسير_هل_نوع` | `pyats.utils.strings.TypeGuesser.is_type` | دالة |
| `بياتس_وتيلس_وبجيكتس_R` | `pyats.utils.objects.R` | دالة |
| `بياتس_وتيلس_وبجيكتس_جد` | `pyats.utils.objects.Find` | دالة |
| `بياتس_وتيلس_وبجيكتس_جد_جد` | `pyats.utils.objects.Find.find` | دالة |
| `بياتس_وتيلس_وبجيكتس_جد_ريسيت_مفاتيح` | `pyats.utils.objects.Find.reset_keys` | دالة |
| `بياتس_وتيلس_وبجيكتس_جمّع_مفاتيح` | `pyats.utils.objects.GroupKeys` | دالة |
| `بياتس_وتيلس_وبجيكتس_جمّع_مفاتيح_جمّع_مفاتيح` | `pyats.utils.objects.GroupKeys.group_keys` | دالة |
| `بياتس_وتيلس_وبجيكتس_نوت` | `pyats.utils.objects.Not` | دالة |
| `بياتس_وتيلس_وبجيكتس_نوت_يكسيستس` | `pyats.utils.objects.NotExists` | دالة |
| `بياتس_وتيلس_وبجيكتس_وبيراتور` | `pyats.utils.objects.Operator` | دالة |
| `بياتس_وتيلس_وبجيكتس_وبيراتور_طابق` | `pyats.utils.objects.Operator.match` | دالة |
| `بياتس_وتيلس_وبجيكتس_يحتوي` | `pyats.utils.objects.Contains` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_فليكس_فليكس_يمبورتير` | `pyats.utils.import_utils.flex.FlexImporter` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_فليكس_فليكس_يمبورتير_حمّل` | `pyats.utils.import_utils.flex.FlexImporter.load` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_فليكس_فليكس_يمبورتير_حمّل_مودول_فروم_ملف` | `pyats.utils.import_utils.flex.FlexImporter.load_module_from_file` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_لودير` | `pyats.utils.import_utils.legacy.LegacyLoader` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_لودير_إنشاء_مودول` | `pyats.utils.import_utils.legacy.LegacyLoader.create_module` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_لودير_يكسيك_مودول` | `pyats.utils.import_utils.legacy.LegacyLoader.exec_module` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير` | `pyats.utils.import_utils.legacy.LegacyImporter` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_اعكس_ترانسلات` | `pyats.utils.import_utils.legacy.LegacyImporter.reverse_translate` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ترانسلات` | `pyats.utils.import_utils.legacy.LegacyImporter.translate` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_جد_سبيك` | `pyats.utils.import_utils.legacy.LegacyImporter.find_spec` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ريجيستير` | `pyats.utils.import_utils.legacy.LegacyImporter.register` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ينستال` | `pyats.utils.import_utils.legacy.LegacyImporter.install` | دالة |
| `بياتس_وتيلس_يمبورت_وتيلس_ليجاسي_ليجاسي_يمبورتير_ينفاليدات_كاتشيس` | `pyats.utils.import_utils.legacy.LegacyImporter.invalidate_caches` | دالة |
| `بياتس_وتيلس_بارسير_ONE_OR_MORE` | `pyats.utils.parser.ONE_OR_MORE` | ثابت |
| `بياتس_وتيلس_بارسير_ZERO_OR_MORE` | `pyats.utils.parser.ZERO_OR_MORE` | ثابت |
| `بياتس_وتيلس_بارسير_بارسير` | `pyats.utils.parser.PARSER` | ثابت |
| `بياتس_وتيلس_بارسير_ريميندير` | `pyats.utils.parser.REMAINDER` | ثابت |
| `بياتس_وتيلس_بارسير_سوبريس` | `pyats.utils.parser.SUPPRESS` | ثابت |
| `بياتس_وتيلس_بارسير_وبتيونال` | `pyats.utils.parser.OPTIONAL` | ثابت |
