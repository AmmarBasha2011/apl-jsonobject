# مكتبة jsonobject للغة APL

مكتبة jsonobject للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonobject`.

## التثبيت

```
عمار مكتبة تحميل jsonobject
```

أو من داخل مشروعك:

```apl
استورد jsonobject
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonobject`، فلازم تكون متسطبة:

```
pip install jsonobject
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 90، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي` | `jsonobject.base_properties.AssertTypeProperty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_اسيرت_نوع` | `jsonobject.base_properties.AssertTypeProperty.assert_type` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_سيليكتيف_كويرك` | `jsonobject.base_properties.AssertTypeProperty.selective_coerce` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_وراب` | `jsonobject.base_properties.AssertTypeProperty.wrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_اسيرت_نوع_بروبيرتي_ونوراب` | `jsonobject.base_properties.AssertTypeProperty.unwrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي` | `jsonobject.base_properties.DefaultProperty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_قيمة_إلى_بروبيرتي` | `jsonobject.base_properties.DefaultProperty.value_to_property` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_قيمة_إلى_بيثون` | `jsonobject.base_properties.DefaultProperty.value_to_python` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_وراب` | `jsonobject.base_properties.DefaultProperty.wrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_افتراضي_بروبيرتي_ونوراب` | `jsonobject.base_properties.DefaultProperty.unwrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي` | `jsonobject.base_properties.JsonProperty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_إلى_بيثون` | `jsonobject.base_properties.JsonProperty.to_python` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_إلى_جسون` | `jsonobject.base_properties.JsonProperty.to_json` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_استثناء` | `jsonobject.base_properties.JsonProperty.exclude` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_فاليدات` | `jsonobject.base_properties.JsonProperty.validate` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_وراب` | `jsonobject.base_properties.JsonProperty.wrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_ونوراب` | `jsonobject.base_properties.JsonProperty.unwrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_يمبتي` | `jsonobject.base_properties.JsonProperty.empty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_بروبيرتي_ينيت_بروبيرتي` | `jsonobject.base_properties.JsonProperty.init_property` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي` | `jsonobject.base_properties.JsonContainerProperty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_إلى_عنصر_غلاف` | `jsonobject.base_properties.JsonContainerProperty.to_item_wrapper` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_وراب` | `jsonobject.base_properties.JsonContainerProperty.wrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_ونوراب` | `jsonobject.base_properties.JsonContainerProperty.unwrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_يمبتي` | `jsonobject.base_properties.JsonContainerProperty.empty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_جسون_كونتينير_بروبيرتي_ينيت_بروبيرتي` | `jsonobject.base_properties.JsonContainerProperty.init_property` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_مجرد_تاريخ_بروبيرتي` | `jsonobject.base_properties.AbstractDateProperty` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_مجرد_تاريخ_بروبيرتي_وراب` | `jsonobject.base_properties.AbstractDateProperty.wrap` | دالة |
| `جسونوبجيكت_أساس_بروبيرتيس_مجرد_تاريخ_بروبيرتي_ونوراب` | `jsonobject.base_properties.AbstractDateProperty.unwrap` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_أساس` | `jsonobject.base.JsonObjectBase` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_أساس_إلى_جسون` | `jsonobject.base.JsonObjectBase.to_json` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_أساس_بروبيرتيس` | `jsonobject.base.JsonObjectBase.properties` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_أساس_ضبط_راو_قيمة` | `jsonobject.base.JsonObjectBase.set_raw_value` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_أساس_فاليدات` | `jsonobject.base.JsonObjectBase.validate` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_أساس_وراب` | `jsonobject.base.JsonObjectBase.wrap` | دالة |
| `جسونوبجيكت_أساس_جسون_وبجيكت_ميتا` | `jsonobject.base.JsonObjectMeta` | دالة |
| `جسونوبجيكت_أساس_نوع_إعداد` | `jsonobject.base.TypeConfig` | دالة |
| `جسونوبجيكت_أساس_نوع_إعداد_ريبلاك` | `jsonobject.base.TypeConfig.replace` | دالة |
| `جسونوبجيكت_أساس_نوع_إعداد_وبداتيد` | `jsonobject.base.TypeConfig.updated` | دالة |
| `جسونوبجيكت_ابي_جسون_وبجيكت` | `jsonobject.api.JsonObject` | دالة |
| `جسونوبجيكت_بروبيرتيس_بولين_بروبيرتي` | `jsonobject.properties.BooleanProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_تاريخ_بروبيرتي` | `jsonobject.properties.DateProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_تاريخ_وقت_بروبيرتي` | `jsonobject.properties.DateTimeProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_ديسيمال_بروبيرتي` | `jsonobject.properties.DecimalProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_ديسيمال_بروبيرتي_وراب` | `jsonobject.properties.DecimalProperty.wrap` | دالة |
| `جسونوبجيكت_بروبيرتيس_ديسيمال_بروبيرتي_ونوراب` | `jsonobject.properties.DecimalProperty.unwrap` | دالة |
| `جسونوبجيكت_بروبيرتيس_ضبط_بروبيرتي` | `jsonobject.properties.SetProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_عشري_بروبيرتي` | `jsonobject.properties.FloatProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_عشري_بروبيرتي_سيليكتيف_كويرك` | `jsonobject.properties.FloatProperty.selective_coerce` | دالة |
| `جسونوبجيكت_بروبيرتيس_قائمة_بروبيرتي` | `jsonobject.properties.ListProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_قاموس_بروبيرتي` | `jsonobject.properties.DictProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_نص_بروبيرتي` | `jsonobject.properties.StringProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_نص_بروبيرتي_سيليكتيف_كويرك` | `jsonobject.properties.StringProperty.selective_coerce` | دالة |
| `جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي` | `jsonobject.properties.ObjectProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي_افتراضي` | `jsonobject.properties.ObjectProperty.default` | دالة |
| `جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي_وراب` | `jsonobject.properties.ObjectProperty.wrap` | دالة |
| `جسونوبجيكت_بروبيرتيس_وبجيكت_بروبيرتي_ونوراب` | `jsonobject.properties.ObjectProperty.unwrap` | دالة |
| `جسونوبجيكت_بروبيرتيس_وقت_بروبيرتي` | `jsonobject.properties.TimeProperty` | دالة |
| `جسونوبجيكت_بروبيرتيس_ينتيجير_بروبيرتي` | `jsonobject.properties.IntegerProperty` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري` | `jsonobject.containers.JsonArray` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_أدرج` | `jsonobject.containers.JsonArray.insert` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_ألحق` | `jsonobject.containers.JsonArray.append` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_احذف` | `jsonobject.containers.JsonArray.remove` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_اسحب` | `jsonobject.containers.JsonArray.pop` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_اعكس` | `jsonobject.containers.JsonArray.reverse` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_رتّب` | `jsonobject.containers.JsonArray.sort` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_فاليدات` | `jsonobject.containers.JsonArray.validate` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_اري_مدّد` | `jsonobject.containers.JsonArray.extend` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط` | `jsonobject.containers.JsonSet` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_أضف` | `jsonobject.containers.JsonSet.add` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_اتحاد_حدّث` | `jsonobject.containers.JsonSet.union_update` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_احذف` | `jsonobject.containers.JsonSet.remove` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_اسحب` | `jsonobject.containers.JsonSet.pop` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_امسح` | `jsonobject.containers.JsonSet.clear` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_تجاهل` | `jsonobject.containers.JsonSet.discard` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_تقاطع_حدّث` | `jsonobject.containers.JsonSet.intersection_update` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_حدّث` | `jsonobject.containers.JsonSet.update` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_فاليدات` | `jsonobject.containers.JsonSet.validate` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_فرق_حدّث` | `jsonobject.containers.JsonSet.difference_update` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_ضبط_متماثل_فرق_حدّث` | `jsonobject.containers.JsonSet.symmetric_difference_update` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_قاموس` | `jsonobject.containers.JsonDict` | دالة |
| `جسونوبجيكت_كونتينيرس_جسون_قاموس_فاليدات` | `jsonobject.containers.JsonDict.validate` | دالة |
| `جسونوبجيكت_وتيلس_سيمبل_قاموس` | `jsonobject.utils.SimpleDict` | دالة |
| `جسونوبجيكت_وتيلس_سيمبل_قاموس_اسحب` | `jsonobject.utils.SimpleDict.pop` | دالة |
| `جسونوبجيكت_وتيلس_سيمبل_قاموس_اسحب_عنصراً` | `jsonobject.utils.SimpleDict.popitem` | دالة |
| `جسونوبجيكت_وتيلس_سيمبل_قاموس_امسح` | `jsonobject.utils.SimpleDict.clear` | دالة |
| `جسونوبجيكت_وتيلس_سيمبل_قاموس_حدّث` | `jsonobject.utils.SimpleDict.update` | دالة |
| `جسونوبجيكت_وتيلس_سيمبل_قاموس_ضبط_افتراضي` | `jsonobject.utils.SimpleDict.setdefault` | دالة |
| `جسونوبجيكت_يكسيبتيونس_احذف_نوت_الويد` | `jsonobject.exceptions.DeleteNotAllowed` | دالة |
| `جسونوبجيكت_يكسيبتيونس_باد_قيمة_خطأ` | `jsonobject.exceptions.BadValueError` | دالة |
| `جسونوبجيكت_يكسيبتيونس_ورابينج_اتريبوت_خطأ` | `jsonobject.exceptions.WrappingAttributeError` | دالة |
| `جسونوبجيكت_أساس_CLASS_سيتينجس_ATTR` | `jsonobject.base.CLASS_SETTINGS_ATTR` | ثابت |
