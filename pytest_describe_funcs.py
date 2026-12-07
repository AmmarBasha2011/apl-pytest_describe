"""مولّد تلقائياً — مكتبة pytest_describe لـ APL.

مكتبة pytest_describe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_describe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DESCRIBE_FUNCS = {
    "بيتيست_ديسكريب_بلوجين_بيتيست_ادوبتيون": "pytest_describe.plugin.pytest_addoption",
    "بيتيست_ديسكريب_بلوجين_بيتيست_بيكوليكت_ماكيتيم": "pytest_describe.plugin.pytest_pycollect_makeitem",
    "بيتيست_ديسكريب_بلوجين_بيتيست_جينيرات_تيستس": "pytest_describe.plugin.pytest_generate_tests",
    "بيتيست_ديسكريب_بلوجين_تراك_فونكتيون": "pytest_describe.plugin.trace_function",
    "بيتيست_ديسكريب_بلوجين_جاثير_ديسكريب_سيلس": "pytest_describe.plugin.gather_describe_cells",
    "بيتيست_ديسكريب_بلوجين_جد_ارجومينت_سيلس": "pytest_describe.plugin.find_argument_cells",
    "بيتيست_ديسكريب_بلوجين_جلب_ديسكريب_ارجس": "pytest_describe.plugin.get_describe_args",
    "بيتيست_ديسكريب_بلوجين_جلب_ديسكريب_فونكتيونس": "pytest_describe.plugin.get_describe_functions",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_ارجومينت": "pytest_describe.plugin.DescribeArgument",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_ارجومينت_خطأ": "pytest_describe.plugin.DescribeArgumentError",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك": "pytest_describe.plugin.DescribeBlock",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_فروم_بارينت": "pytest_describe.plugin.DescribeBlock.from_parent",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_فونكناميفيلتير": "pytest_describe.plugin.DescribeBlock.funcnamefilter",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_كلاسناميفيلتير": "pytest_describe.plugin.DescribeBlock.classnamefilter",
    "بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_كوليكت": "pytest_describe.plugin.DescribeBlock.collect",
    "بيتيست_ديسكريب_بلوجين_ماك_مودول_فروم_فونكتيون": "pytest_describe.plugin.make_module_from_function",
    "بيتيست_ديسكريب_بلوجين_ماك_ينجيكتور_فيكستور": "pytest_describe.plugin.make_injector_fixture",
    "بيتيست_ديسكريب_بلوجين_هل_فونكتيون_ور_فيكستور": "pytest_describe.plugin.is_function_or_fixture",
    "بيتيست_ديسكريب_بلوجين_هل_فيكستور_فونكتيون_ديفينيتيون": "pytest_describe.plugin.is_fixture_function_definition",
    "بيتيست_ديسكريب_بلوجين_يفالوات_شاريد_بيهافيور": "pytest_describe.plugin.evaluate_shared_behavior",
    "بيتيست_ديسكريب_بلوجين_ينجيكت_ديسكريب_فيكستوريس": "pytest_describe.plugin.inject_describe_fixtures",
    "بيتيست_ديسكريب_شاريد_بيهافيس_ليك": "pytest_describe.shared.behaves_like",
}

PYTEST_DESCRIBE_CONSTS = {
    "بيتيست_ديسكريب_بلوجين_ينجيكتور_فيكستور_NAME": "pytest_describe.plugin.INJECTOR_FIXTURE_NAME",
}

IMPORT_MODULES = ['pytest_describe', 'pytest_describe.plugin', 'pytest_describe.shared']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_describe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DESCRIBE_HELP = [
    "# pytest_describe - مكتبة pytest_describe للغة APL",
]

_PYTEST_DESCRIBE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_describe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DESCRIBE_CONSTS:
        return PYTEST_DESCRIBE_CONSTS[word]
    if word in PYTEST_DESCRIBE_FUNCS:
        return PYTEST_DESCRIBE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DESCRIBE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DESCRIBE_TOKEN.sub(_pytest_describe_replace, text)
