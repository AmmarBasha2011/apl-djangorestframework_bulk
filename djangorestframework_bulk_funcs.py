"""مولّد تلقائياً — مكتبة djangorestframework_bulk لـ APL.

مكتبة rest_framework_bulk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rest_framework_bulk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGORESTFRAMEWORK_BULK_FUNCS = {
    "ريست_فراميورك_بولك_درف_2_سيرياليزيرس_بولك_سيرياليزير_ميكسين": "rest_framework_bulk.drf2.serializers.BulkSerializerMixin",
    "ريست_فراميورك_بولك_درف_2_سيرياليزيرس_بولك_قائمة_سيرياليزير": "rest_framework_bulk.drf2.serializers.BulkListSerializer",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_إنشاء_موديل_ميكسين": "rest_framework_bulk.drf2.mixins.BulkCreateModelMixin",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_إنشاء_موديل_ميكسين_إنشاء": "rest_framework_bulk.drf2.mixins.BulkCreateModelMixin.create",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_حدّث_موديل_ميكسين": "rest_framework_bulk.drf2.mixins.BulkUpdateModelMixin",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_حدّث_موديل_ميكسين_بارتيال_بولك_حدّث": "rest_framework_bulk.drf2.mixins.BulkUpdateModelMixin.partial_bulk_update",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_حدّث_موديل_ميكسين_بولك_حدّث": "rest_framework_bulk.drf2.mixins.BulkUpdateModelMixin.bulk_update",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_حدّث_موديل_ميكسين_جلب_وبجيكت": "rest_framework_bulk.drf2.mixins.BulkUpdateModelMixin.get_object",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_ديستروي_موديل_ميكسين": "rest_framework_bulk.drf2.mixins.BulkDestroyModelMixin",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_ديستروي_موديل_ميكسين_الو_بولك_ديستروي": "rest_framework_bulk.drf2.mixins.BulkDestroyModelMixin.allow_bulk_destroy",
    "ريست_فراميورك_بولك_درف_2_ميكسينس_بولك_ديستروي_موديل_ميكسين_بولك_ديستروي": "rest_framework_bulk.drf2.mixins.BulkDestroyModelMixin.bulk_destroy",
    "ريست_فراميورك_بولك_درف_3_سيرياليزيرس_بولك_سيرياليزير_ميكسين": "rest_framework_bulk.drf3.serializers.BulkSerializerMixin",
    "ريست_فراميورك_بولك_درف_3_سيرياليزيرس_بولك_سيرياليزير_ميكسين_إلى_ينتيرنال_قيمة": "rest_framework_bulk.drf3.serializers.BulkSerializerMixin.to_internal_value",
    "ريست_فراميورك_بولك_درف_3_سيرياليزيرس_بولك_قائمة_سيرياليزير": "rest_framework_bulk.drf3.serializers.BulkListSerializer",
    "ريست_فراميورك_بولك_درف_3_سيرياليزيرس_بولك_قائمة_سيرياليزير_حدّث": "rest_framework_bulk.drf3.serializers.BulkListSerializer.update",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_إنشاء_موديل_ميكسين": "rest_framework_bulk.drf3.mixins.BulkCreateModelMixin",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_إنشاء_موديل_ميكسين_إنشاء": "rest_framework_bulk.drf3.mixins.BulkCreateModelMixin.create",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_إنشاء_موديل_ميكسين_بيرفورم_بولك_إنشاء": "rest_framework_bulk.drf3.mixins.BulkCreateModelMixin.perform_bulk_create",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_حدّث_موديل_ميكسين": "rest_framework_bulk.drf3.mixins.BulkUpdateModelMixin",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_حدّث_موديل_ميكسين_بارتيال_بولك_حدّث": "rest_framework_bulk.drf3.mixins.BulkUpdateModelMixin.partial_bulk_update",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_حدّث_موديل_ميكسين_بولك_حدّث": "rest_framework_bulk.drf3.mixins.BulkUpdateModelMixin.bulk_update",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_حدّث_موديل_ميكسين_بيرفورم_بولك_حدّث": "rest_framework_bulk.drf3.mixins.BulkUpdateModelMixin.perform_bulk_update",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_حدّث_موديل_ميكسين_بيرفورم_حدّث": "rest_framework_bulk.drf3.mixins.BulkUpdateModelMixin.perform_update",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_حدّث_موديل_ميكسين_جلب_وبجيكت": "rest_framework_bulk.drf3.mixins.BulkUpdateModelMixin.get_object",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_ديستروي_موديل_ميكسين": "rest_framework_bulk.drf3.mixins.BulkDestroyModelMixin",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_ديستروي_موديل_ميكسين_الو_بولك_ديستروي": "rest_framework_bulk.drf3.mixins.BulkDestroyModelMixin.allow_bulk_destroy",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_ديستروي_موديل_ميكسين_بولك_ديستروي": "rest_framework_bulk.drf3.mixins.BulkDestroyModelMixin.bulk_destroy",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_ديستروي_موديل_ميكسين_بيرفورم_بولك_ديستروي": "rest_framework_bulk.drf3.mixins.BulkDestroyModelMixin.perform_bulk_destroy",
    "ريست_فراميورك_بولك_درف_3_ميكسينس_بولك_ديستروي_موديل_ميكسين_بيرفورم_ديستروي": "rest_framework_bulk.drf3.mixins.BulkDestroyModelMixin.perform_destroy",
}

DJANGORESTFRAMEWORK_BULK_CONSTS = {
}

IMPORT_MODULES = ['rest_framework_bulk', 'rest_framework_bulk.drf2.mixins', 'rest_framework_bulk.drf2.serializers', 'rest_framework_bulk.drf3.mixins', 'rest_framework_bulk.drf3.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:rest_framework_bulk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGORESTFRAMEWORK_BULK_HELP = [
    "# djangorestframework_bulk - مكتبة rest_framework_bulk للغة APL",
]

_DJANGORESTFRAMEWORK_BULK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _djangorestframework_bulk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGORESTFRAMEWORK_BULK_CONSTS:
        return DJANGORESTFRAMEWORK_BULK_CONSTS[word]
    if word in DJANGORESTFRAMEWORK_BULK_FUNCS:
        return DJANGORESTFRAMEWORK_BULK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGORESTFRAMEWORK_BULK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGORESTFRAMEWORK_BULK_TOKEN.sub(_djangorestframework_bulk_replace, text)
