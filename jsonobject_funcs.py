"""مولّد تلقائياً — مكتبة jsonobject لـ APL.

مكتبة jsonobject للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonobject، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONOBJECT_FUNCS = {
    "جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي": "jsonobject.base_properties.AssertTypeProperty",
    "جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_اسيرت_نوع": "jsonobject.base_properties.AssertTypeProperty.assert_type",
    "جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_سيليكتيف_كويرك": "jsonobject.base_properties.AssertTypeProperty.selective_coerce",
    "جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_وراب": "jsonobject.base_properties.AssertTypeProperty.wrap",
    "جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_ونوراب": "jsonobject.base_properties.AssertTypeProperty.unwrap",
    "جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي": "jsonobject.base_properties.DefaultProperty",
    "جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_قيمة_إلى_بروبيرتي": "jsonobject.base_properties.DefaultProperty.value_to_property",
    "جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_قيمة_إلى_بيثون": "jsonobject.base_properties.DefaultProperty.value_to_python",
    "جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_وراب": "jsonobject.base_properties.DefaultProperty.wrap",
    "جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_ونوراب": "jsonobject.base_properties.DefaultProperty.unwrap",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي": "jsonobject.base_properties.JsonProperty",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_إلى_بيثون": "jsonobject.base_properties.JsonProperty.to_python",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_إلى_جسون": "jsonobject.base_properties.JsonProperty.to_json",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_استثناء": "jsonobject.base_properties.JsonProperty.exclude",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_فاليدات": "jsonobject.base_properties.JsonProperty.validate",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_وراب": "jsonobject.base_properties.JsonProperty.wrap",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_ونوراب": "jsonobject.base_properties.JsonProperty.unwrap",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_يمبتي": "jsonobject.base_properties.JsonProperty.empty",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_ينيت_بروبيرتي": "jsonobject.base_properties.JsonProperty.init_property",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي": "jsonobject.base_properties.JsonContainerProperty",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_إلى_عنصر_غلاف": "jsonobject.base_properties.JsonContainerProperty.to_item_wrapper",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_وراب": "jsonobject.base_properties.JsonContainerProperty.wrap",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_ونوراب": "jsonobject.base_properties.JsonContainerProperty.unwrap",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_يمبتي": "jsonobject.base_properties.JsonContainerProperty.empty",
    "جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_ينيت_بروبيرتي": "jsonobject.base_properties.JsonContainerProperty.init_property",
    "جسونوبجيكت_أساس_بروبيرتيس_مجرد_تاريخ_بروبيرتي": "jsonobject.base_properties.AbstractDateProperty",
    "جسونوبجيكت_أساس_بروبيرتيس_مجرد_تاريخ_بروبيرتي_وراب": "jsonobject.base_properties.AbstractDateProperty.wrap",
    "جسونوبجيكت_أساس_بروبيرتيس_مجرد_تاريخ_بروبيرتي_ونوراب": "jsonobject.base_properties.AbstractDateProperty.unwrap",
    "جسونوبجيكت_أساس_جسون_وبجيكت_أساس": "jsonobject.base.JsonObjectBase",
    "جسونوبجيكت_أساس_جسون_وبجيكت_أساس_إلى_جسون": "jsonobject.base.JsonObjectBase.to_json",
    "جسونوبجيكت_أساس_جسون_وبجيكت_أساس_بروبيرتيس": "jsonobject.base.JsonObjectBase.properties",
    "جسونوبجيكت_أساس_جسون_وبجيكت_أساس_ضبط_راو_قيمة": "jsonobject.base.JsonObjectBase.set_raw_value",
    "جسونوبجيكت_أساس_جسون_وبجيكت_أساس_فاليدات": "jsonobject.base.JsonObjectBase.validate",
    "جسونوبجيكت_أساس_جسون_وبجيكت_أساس_وراب": "jsonobject.base.JsonObjectBase.wrap",
    "جسونوبجيكت_أساس_جسون_وبجيكت_ميتا": "jsonobject.base.JsonObjectMeta",
    "جسونوبجيكت_أساس_نوع_إعداد": "jsonobject.base.TypeConfig",
    "جسونوبجيكت_أساس_نوع_إعداد_ريبلاك": "jsonobject.base.TypeConfig.replace",
    "جسونوبجيكت_أساس_نوع_إعداد_وبداتيد": "jsonobject.base.TypeConfig.updated",
    "جسونوبجيكت_ابي_جسون_وبجيكت": "jsonobject.api.JsonObject",
    "جسونوبجيكت_بروبيرتيس_بولين_بروبيرتي": "jsonobject.properties.BooleanProperty",
    "جسونوبجيكت_بروبيرتيس_تاريخ_بروبيرتي": "jsonobject.properties.DateProperty",
    "جسونوبجيكت_بروبيرتيس_تاريخ_وقت_بروبيرتي": "jsonobject.properties.DateTimeProperty",
    "جسونوبجيكت_بروبيرتيس_ديسيمال_بروبيرتي": "jsonobject.properties.DecimalProperty",
    "جسونوبجيكت_بروبيرتيس_ديسيمال_بروبيرتي_وراب": "jsonobject.properties.DecimalProperty.wrap",
    "جسونوبجيكت_بروبيرتيس_ديسيمال_بروبيرتي_ونوراب": "jsonobject.properties.DecimalProperty.unwrap",
    "جسونوبجيكت_بروبيرتيس_ضبط_بروبيرتي": "jsonobject.properties.SetProperty",
    "جسونوبجيكت_بروبيرتيس_عشري_بروبيرتي": "jsonobject.properties.FloatProperty",
    "جسونوبجيكت_بروبيرتيس_عشري_بروبيرتي_سيليكتيف_كويرك": "jsonobject.properties.FloatProperty.selective_coerce",
    "جسونوبجيكت_بروبيرتيس_قائمة_بروبيرتي": "jsonobject.properties.ListProperty",
    "جسونوبجيكت_بروبيرتيس_قاموس_بروبيرتي": "jsonobject.properties.DictProperty",
    "جسونوبجيكت_بروبيرتيس_نص_بروبيرتي": "jsonobject.properties.StringProperty",
    "جسونوبجيكت_بروبيرتيس_نص_بروبيرتي_سيليكتيف_كويرك": "jsonobject.properties.StringProperty.selective_coerce",
    "جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي": "jsonobject.properties.ObjectProperty",
    "جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي_افتراضي": "jsonobject.properties.ObjectProperty.default",
    "جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي_وراب": "jsonobject.properties.ObjectProperty.wrap",
    "جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي_ونوراب": "jsonobject.properties.ObjectProperty.unwrap",
    "جسونوبجيكت_بروبيرتيس_وقت_بروبيرتي": "jsonobject.properties.TimeProperty",
    "جسونوبجيكت_بروبيرتيس_ينتيجير_بروبيرتي": "jsonobject.properties.IntegerProperty",
    "جسونوبجيكت_كونتينيرس_جسون_اري": "jsonobject.containers.JsonArray",
    "جسونوبجيكت_كونتينيرس_جسون_اري_أدرج": "jsonobject.containers.JsonArray.insert",
    "جسونوبجيكت_كونتينيرس_جسون_اري_ألحق": "jsonobject.containers.JsonArray.append",
    "جسونوبجيكت_كونتينيرس_جسون_اري_احذف": "jsonobject.containers.JsonArray.remove",
    "جسونوبجيكت_كونتينيرس_جسون_اري_اسحب": "jsonobject.containers.JsonArray.pop",
    "جسونوبجيكت_كونتينيرس_جسون_اري_اعكس": "jsonobject.containers.JsonArray.reverse",
    "جسونوبجيكت_كونتينيرس_جسون_اري_رتّب": "jsonobject.containers.JsonArray.sort",
    "جسونوبجيكت_كونتينيرس_جسون_اري_فاليدات": "jsonobject.containers.JsonArray.validate",
    "جسونوبجيكت_كونتينيرس_جسون_اري_مدّد": "jsonobject.containers.JsonArray.extend",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط": "jsonobject.containers.JsonSet",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_أضف": "jsonobject.containers.JsonSet.add",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_اتحاد_حدّث": "jsonobject.containers.JsonSet.union_update",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_احذف": "jsonobject.containers.JsonSet.remove",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_اسحب": "jsonobject.containers.JsonSet.pop",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_امسح": "jsonobject.containers.JsonSet.clear",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_تجاهل": "jsonobject.containers.JsonSet.discard",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_تقاطع_حدّث": "jsonobject.containers.JsonSet.intersection_update",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_حدّث": "jsonobject.containers.JsonSet.update",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_فاليدات": "jsonobject.containers.JsonSet.validate",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_فرق_حدّث": "jsonobject.containers.JsonSet.difference_update",
    "جسونوبجيكت_كونتينيرس_جسون_ضبط_متماثل_فرق_حدّث": "jsonobject.containers.JsonSet.symmetric_difference_update",
    "جسونوبجيكت_كونتينيرس_جسون_قاموس": "jsonobject.containers.JsonDict",
    "جسونوبجيكت_كونتينيرس_جسون_قاموس_فاليدات": "jsonobject.containers.JsonDict.validate",
    "جسونوبجيكت_وتيلس_سيمبل_قاموس": "jsonobject.utils.SimpleDict",
    "جسونوبجيكت_وتيلس_سيمبل_قاموس_اسحب": "jsonobject.utils.SimpleDict.pop",
    "جسونوبجيكت_وتيلس_سيمبل_قاموس_اسحب_عنصراً": "jsonobject.utils.SimpleDict.popitem",
    "جسونوبجيكت_وتيلس_سيمبل_قاموس_امسح": "jsonobject.utils.SimpleDict.clear",
    "جسونوبجيكت_وتيلس_سيمبل_قاموس_حدّث": "jsonobject.utils.SimpleDict.update",
    "جسونوبجيكت_وتيلس_سيمبل_قاموس_ضبط_افتراضي": "jsonobject.utils.SimpleDict.setdefault",
    "جسونوبجيكت_يكسيبتيونس_احذف_نوت_الويد": "jsonobject.exceptions.DeleteNotAllowed",
    "جسونوبجيكت_يكسيبتيونس_باد_قيمة_خطأ": "jsonobject.exceptions.BadValueError",
    "جسونوبجيكت_يكسيبتيونس_ورابينج_اتريبوت_خطأ": "jsonobject.exceptions.WrappingAttributeError",
}

JSONOBJECT_CONSTS = {
    "جسونوبجيكت_أساس_CLASS_سيتينجس_ATTR": "jsonobject.base.CLASS_SETTINGS_ATTR",
}

IMPORT_MODULES = ['jsonobject', 'jsonobject.api', 'jsonobject.base', 'jsonobject.base_properties', 'jsonobject.containers', 'jsonobject.exceptions', 'jsonobject.properties', 'jsonobject.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jsonobject)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONOBJECT_HELP = [
    "# jsonobject - مكتبة jsonobject للغة APL",
]

_JSONOBJECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonobject_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONOBJECT_CONSTS:
        return JSONOBJECT_CONSTS[word]
    if word in JSONOBJECT_FUNCS:
        return JSONOBJECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONOBJECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONOBJECT_TOKEN.sub(_jsonobject_replace, text)
