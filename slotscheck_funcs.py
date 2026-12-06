"""مولّد تلقائياً — مكتبة slotscheck لـ APL.

مكتبة slotscheck للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slotscheck، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLOTSCHECK_FUNCS = {
    "سلوتستشيك_إعداد_إعداد": "slotscheck.config.Config",
    "سلوتستشيك_إعداد_إعداد_ابلي": "slotscheck.config.Config.apply",
    "سلوتستشيك_إعداد_بارتيال_إعداد": "slotscheck.config.PartialConfig",
    "سلوتستشيك_إعداد_بارتيال_إعداد_حمّل": "slotscheck.config.PartialConfig.load",
    "سلوتستشيك_إعداد_جد_إعداد_ملف": "slotscheck.config.find_config_file",
    "سلوتستشيك_إعداد_كوليكت": "slotscheck.config.collect",
    "سلوتستشيك_إعداد_ينفاليد_قيمة_نوع": "slotscheck.config.InvalidValueType",
    "سلوتستشيك_إعداد_ينفاليد_مفاتيح": "slotscheck.config.InvalidKeys",
    "سلوتستشيك_تشيكس_ديفينيس_سلوتس": "slotscheck.checks.defines_slots",
    "سلوتستشيك_تشيكس_سلوتس": "slotscheck.checks.slots",
    "سلوتستشيك_تشيكس_سلوتس_وفيرلاب": "slotscheck.checks.slots_overlap",
    "سلوتستشيك_تشيكس_كاوسيس_دوندير_قاموس": "slotscheck.checks.causes_dunder_dict",
    "سلوتستشيك_تشيكس_هل_مجرد": "slotscheck.checks.is_abstract",
    "سلوتستشيك_تشيكس_ونوسيد_سلوتس": "slotscheck.checks.unused_slots",
    "سلوتستشيك_تشيكس_يملك_دوبليكات_سلوتس": "slotscheck.checks.has_duplicate_slots",
    "سلوتستشيك_تشيكس_يملك_يمبليسيت_دوندير_قاموس": "slotscheck.checks.has_implicit_dunder_dict",
    "سلوتستشيك_ديسكوفيري_باكاج": "slotscheck.discovery.Package",
    "سلوتستشيك_ديسكوفيري_باكاج_ديسبلي": "slotscheck.discovery.Package.display",
    "سلوتستشيك_ديسكوفيري_باكاج_روت": "slotscheck.discovery.package_root",
    "سلوتستشيك_ديسكوفيري_باكاج_فيلتيرنام": "slotscheck.discovery.Package.filtername",
    "سلوتستشيك_ديسكوفيري_باكاج_ميرج": "slotscheck.discovery.Package.merge",
    "سلوتستشيك_ديسكوفيري_جد_مودوليس": "slotscheck.discovery.find_modules",
    "سلوتستشيك_ديسكوفيري_فيليد_يمبورت": "slotscheck.discovery.FailedImport",
    "سلوتستشيك_ديسكوفيري_كونسوليدات": "slotscheck.discovery.consolidate",
    "سلوتستشيك_ديسكوفيري_ملف_نوت_ين_سيس_مسار_خطأ": "slotscheck.discovery.FileNotInSysPathError",
    "سلوتستشيك_ديسكوفيري_مودول": "slotscheck.discovery.Module",
    "سلوتستشيك_ديسكوفيري_مودول_تري": "slotscheck.discovery.module_tree",
    "سلوتستشيك_ديسكوفيري_مودول_ديسبلي": "slotscheck.discovery.Module.display",
    "سلوتستشيك_ديسكوفيري_مودول_فيلتيرنام": "slotscheck.discovery.Module.filtername",
    "سلوتستشيك_ديسكوفيري_مودول_لوكاتيد": "slotscheck.discovery.ModuleLocated",
    "سلوتستشيك_ديسكوفيري_مودول_ميرج": "slotscheck.discovery.Module.merge",
    "سلوتستشيك_ديسكوفيري_والك_كلاسيس": "slotscheck.discovery.walk_classes",
    "سلوتستشيك_ديسكوفيري_ونيكسبيكتيد_يمبورت_لوكاتيون": "slotscheck.discovery.UnexpectedImportLocation",
    "سلوتستشيك_كلي_باد_سلوت_ينهيريتانك": "slotscheck.cli.BadSlotInheritance",
    "سلوتستشيك_كلي_باد_سلوت_ينهيريتانك_فور_ديسبلي": "slotscheck.cli.BadSlotInheritance.for_display",
    "سلوتستشيك_كلي_دوبليكات_سلوتس": "slotscheck.cli.DuplicateSlots",
    "سلوتستشيك_كلي_دوبليكات_سلوتس_فور_ديسبلي": "slotscheck.cli.DuplicateSlots.for_display",
    "سلوتستشيك_كلي_روت": "slotscheck.cli.root",
    "سلوتستشيك_كلي_سلوت_ميساجيس": "slotscheck.cli.slot_messages",
    "سلوتستشيك_كلي_شاولد_هاف_سلوتس": "slotscheck.cli.ShouldHaveSlots",
    "سلوتستشيك_كلي_شاولد_هاف_سلوتس_فور_ديسبلي": "slotscheck.cli.ShouldHaveSlots.for_display",
    "سلوتستشيك_كلي_مودول_سكيبيد": "slotscheck.cli.ModuleSkipped",
    "سلوتستشيك_كلي_مودول_سكيبيد_فور_ديسبلي": "slotscheck.cli.ModuleSkipped.for_display",
    "سلوتستشيك_كلي_مودوليس_ريبورت": "slotscheck.cli.ModulesReport",
    "سلوتستشيك_كلي_ميساج": "slotscheck.cli.Message",
    "سلوتستشيك_كلي_ميساج_فور_ديسبلي": "slotscheck.cli.Message.for_display",
    "سلوتستشيك_كلي_نوتيك": "slotscheck.cli.Notice",
    "سلوتستشيك_كلي_نوتيك_فور_ديسبلي": "slotscheck.cli.Notice.for_display",
    "سلوتستشيك_كلي_وفيرلابينج_سلوتس": "slotscheck.cli.OverlappingSlots",
    "سلوتستشيك_كلي_وفيرلابينج_سلوتس_فور_ديسبلي": "slotscheck.cli.OverlappingSlots.for_display",
    "سلوتستشيك_كلي_ونوسيد_سلوتس": "slotscheck.cli.UnusedSlots",
    "سلوتستشيك_كلي_ونوسيد_سلوتس_فور_ديسبلي": "slotscheck.cli.UnusedSlots.for_display",
    "سلوتستشيك_كومون_أضف_سلوتس": "slotscheck.common.add_slots",
    "سلوتستشيك_كومون_بوث": "slotscheck.common.both",
    "سلوتستشيك_كومون_جراوبي": "slotscheck.common.groupby",
    "سلوتستشيك_كومون_طبّق_وبتيونال": "slotscheck.common.map_optional",
    "سلوتستشيك_كومون_فريد": "slotscheck.common.unique",
    "سلوتستشيك_كومون_كومبوس": "slotscheck.common.compose",
    "سلوتستشيك_كومون_هل_بروتوكول": "slotscheck.common.is_protocol",
}

SLOTSCHECK_CONSTS = {
    "سلوتستشيك_إعداد_افتراضي_مودول_استثناء_RE": "slotscheck.config.DEFAULT_MODULE_EXCLUDE_RE",
}

IMPORT_MODULES = ['slotscheck', 'slotscheck.checks', 'slotscheck.cli', 'slotscheck.common', 'slotscheck.config', 'slotscheck.discovery']
IMPORT_CHECK = r"(?<![\w.])(?:slotscheck)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLOTSCHECK_HELP = [
    "# slotscheck - مكتبة slotscheck للغة APL",
]

_SLOTSCHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slotscheck_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLOTSCHECK_CONSTS:
        return SLOTSCHECK_CONSTS[word]
    if word in SLOTSCHECK_FUNCS:
        return SLOTSCHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLOTSCHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLOTSCHECK_TOKEN.sub(_slotscheck_replace, text)
