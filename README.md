Last updated: 2026-12-06

# مكتبة slotscheck للغة APL

مكتبة slotscheck للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `slotscheck`.

## التثبيت

```
عمار مكتبة تحميل slotscheck
```

أو من داخل مشروعك:

```apl
استورد slotscheck
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `slotscheck`، فلازم تكون متسطبة:

```
pip install slotscheck
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 59، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سلوتستشيك_إعداد_إعداد` | `slotscheck.config.Config` | دالة |
| `سلوتستشيك_إعداد_إعداد_ابلي` | `slotscheck.config.Config.apply` | دالة |
| `سلوتستشيك_إعداد_بارتيال_إعداد` | `slotscheck.config.PartialConfig` | دالة |
| `سلوتستشيك_إعداد_بارتيال_إعداد_حمّل` | `slotscheck.config.PartialConfig.load` | دالة |
| `سلوتستشيك_إعداد_جد_إعداد_ملف` | `slotscheck.config.find_config_file` | دالة |
| `سلوتستشيك_إعداد_كوليكت` | `slotscheck.config.collect` | دالة |
| `سلوتستشيك_إعداد_ينفاليد_قيمة_نوع` | `slotscheck.config.InvalidValueType` | دالة |
| `سلوتستشيك_إعداد_ينفاليد_مفاتيح` | `slotscheck.config.InvalidKeys` | دالة |
| `سلوتستشيك_تشيكس_ديفينيس_سلوتس` | `slotscheck.checks.defines_slots` | دالة |
| `سلوتستشيك_تشيكس_سلوتس` | `slotscheck.checks.slots` | دالة |
| `سلوتستشيك_تشيكس_سلوتس_وفيرلاب` | `slotscheck.checks.slots_overlap` | دالة |
| `سلوتستشيك_تشيكس_كاوسيس_دوندير_قاموس` | `slotscheck.checks.causes_dunder_dict` | دالة |
| `سلوتستشيك_تشيكس_هل_مجرد` | `slotscheck.checks.is_abstract` | دالة |
| `سلوتستشيك_تشيكس_ونوسيد_سلوتس` | `slotscheck.checks.unused_slots` | دالة |
| `سلوتستشيك_تشيكس_يملك_دوبليكات_سلوتس` | `slotscheck.checks.has_duplicate_slots` | دالة |
| `سلوتستشيك_تشيكس_يملك_يمبليسيت_دوندير_قاموس` | `slotscheck.checks.has_implicit_dunder_dict` | دالة |
| `سلوتستشيك_ديسكوفيري_باكاج` | `slotscheck.discovery.Package` | دالة |
| `سلوتستشيك_ديسكوفيري_باكاج_ديسبلي` | `slotscheck.discovery.Package.display` | دالة |
| `سلوتستشيك_ديسكوفيري_باكاج_روت` | `slotscheck.discovery.package_root` | دالة |
| `سلوتستشيك_ديسكوفيري_باكاج_فيلتيرنام` | `slotscheck.discovery.Package.filtername` | دالة |
| `سلوتستشيك_ديسكوفيري_باكاج_ميرج` | `slotscheck.discovery.Package.merge` | دالة |
| `سلوتستشيك_ديسكوفيري_جد_مودوليس` | `slotscheck.discovery.find_modules` | دالة |
| `سلوتستشيك_ديسكوفيري_فيليد_يمبورت` | `slotscheck.discovery.FailedImport` | دالة |
| `سلوتستشيك_ديسكوفيري_كونسوليدات` | `slotscheck.discovery.consolidate` | دالة |
| `سلوتستشيك_ديسكوفيري_ملف_نوت_ين_سيس_مسار_خطأ` | `slotscheck.discovery.FileNotInSysPathError` | دالة |
| `سلوتستشيك_ديسكوفيري_مودول` | `slotscheck.discovery.Module` | دالة |
| `سلوتستشيك_ديسكوفيري_مودول_تري` | `slotscheck.discovery.module_tree` | دالة |
| `سلوتستشيك_ديسكوفيري_مودول_ديسبلي` | `slotscheck.discovery.Module.display` | دالة |
| `سلوتستشيك_ديسكوفيري_مودول_فيلتيرنام` | `slotscheck.discovery.Module.filtername` | دالة |
| `سلوتستشيك_ديسكوفيري_مودول_لوكاتيد` | `slotscheck.discovery.ModuleLocated` | دالة |
| `سلوتستشيك_ديسكوفيري_مودول_ميرج` | `slotscheck.discovery.Module.merge` | دالة |
| `سلوتستشيك_ديسكوفيري_والك_كلاسيس` | `slotscheck.discovery.walk_classes` | دالة |
| `سلوتستشيك_ديسكوفيري_ونيكسبيكتيد_يمبورت_لوكاتيون` | `slotscheck.discovery.UnexpectedImportLocation` | دالة |
| `سلوتستشيك_كلي_باد_سلوت_ينهيريتانك` | `slotscheck.cli.BadSlotInheritance` | دالة |
| `سلوتستشيك_كلي_باد_سلوت_ينهيريتانك_فور_ديسبلي` | `slotscheck.cli.BadSlotInheritance.for_display` | دالة |
| `سلوتستشيك_كلي_دوبليكات_سلوتس` | `slotscheck.cli.DuplicateSlots` | دالة |
| `سلوتستشيك_كلي_دوبليكات_سلوتس_فور_ديسبلي` | `slotscheck.cli.DuplicateSlots.for_display` | دالة |
| `سلوتستشيك_كلي_روت` | `slotscheck.cli.root` | دالة |
| `سلوتستشيك_كلي_سلوت_ميساجيس` | `slotscheck.cli.slot_messages` | دالة |
| `سلوتستشيك_كلي_شاولد_هاف_سلوتس` | `slotscheck.cli.ShouldHaveSlots` | دالة |
| `سلوتستشيك_كلي_شاولد_هاف_سلوتس_فور_ديسبلي` | `slotscheck.cli.ShouldHaveSlots.for_display` | دالة |
| `سلوتستشيك_كلي_مودول_سكيبيد` | `slotscheck.cli.ModuleSkipped` | دالة |
| `سلوتستشيك_كلي_مودول_سكيبيد_فور_ديسبلي` | `slotscheck.cli.ModuleSkipped.for_display` | دالة |
| `سلوتستشيك_كلي_مودوليس_ريبورت` | `slotscheck.cli.ModulesReport` | دالة |
| `سلوتستشيك_كلي_ميساج` | `slotscheck.cli.Message` | دالة |
| `سلوتستشيك_كلي_ميساج_فور_ديسبلي` | `slotscheck.cli.Message.for_display` | دالة |
| `سلوتستشيك_كلي_نوتيك` | `slotscheck.cli.Notice` | دالة |
| `سلوتستشيك_كلي_نوتيك_فور_ديسبلي` | `slotscheck.cli.Notice.for_display` | دالة |
| `سلوتستشيك_كلي_وفيرلابينج_سلوتس` | `slotscheck.cli.OverlappingSlots` | دالة |
| `سلوتستشيك_كلي_وفيرلابينج_سلوتس_فور_ديسبلي` | `slotscheck.cli.OverlappingSlots.for_display` | دالة |
| `سلوتستشيك_كلي_ونوسيد_سلوتس` | `slotscheck.cli.UnusedSlots` | دالة |
| `سلوتستشيك_كلي_ونوسيد_سلوتس_فور_ديسبلي` | `slotscheck.cli.UnusedSlots.for_display` | دالة |
| `سلوتستشيك_كومون_أضف_سلوتس` | `slotscheck.common.add_slots` | دالة |
| `سلوتستشيك_كومون_بوث` | `slotscheck.common.both` | دالة |
| `سلوتستشيك_كومون_جراوبي` | `slotscheck.common.groupby` | دالة |
| `سلوتستشيك_كومون_طبّق_وبتيونال` | `slotscheck.common.map_optional` | دالة |
| `سلوتستشيك_كومون_فريد` | `slotscheck.common.unique` | دالة |
| `سلوتستشيك_كومون_كومبوس` | `slotscheck.common.compose` | دالة |
| `سلوتستشيك_كومون_هل_بروتوكول` | `slotscheck.common.is_protocol` | دالة |
| `سلوتستشيك_إعداد_افتراضي_مودول_استثناء_RE` | `slotscheck.config.DEFAULT_MODULE_EXCLUDE_RE` | ثابت |
