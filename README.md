# مكتبة pytest_describe للغة APL

مكتبة pytest_describe للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_describe`.

## التثبيت

```
عمار مكتبة تحميل pytest_describe
```

أو من داخل مشروعك:

```apl
استورد pytest_describe
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_describe`، فلازم تكون متسطبة:

```
pip install pytest-describe
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 22، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_ديسكريب_بلوجين_بيتيست_ادوبتيون` | `pytest_describe.plugin.pytest_addoption` | دالة |
| `بيتيست_ديسكريب_بلوجين_بيتيست_بيكوليكت_ماكيتيم` | `pytest_describe.plugin.pytest_pycollect_makeitem` | دالة |
| `بيتيست_ديسكريب_بلوجين_بيتيست_جينيرات_تيستس` | `pytest_describe.plugin.pytest_generate_tests` | دالة |
| `بيتيست_ديسكريب_بلوجين_تراك_فونكتيون` | `pytest_describe.plugin.trace_function` | دالة |
| `بيتيست_ديسكريب_بلوجين_جاثير_ديسكريب_سيلس` | `pytest_describe.plugin.gather_describe_cells` | دالة |
| `بيتيست_ديسكريب_بلوجين_جد_ارجومينت_سيلس` | `pytest_describe.plugin.find_argument_cells` | دالة |
| `بيتيست_ديسكريب_بلوجين_جلب_ديسكريب_ارجس` | `pytest_describe.plugin.get_describe_args` | دالة |
| `بيتيست_ديسكريب_بلوجين_جلب_ديسكريب_فونكتيونس` | `pytest_describe.plugin.get_describe_functions` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_ارجومينت` | `pytest_describe.plugin.DescribeArgument` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_ارجومينت_خطأ` | `pytest_describe.plugin.DescribeArgumentError` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك` | `pytest_describe.plugin.DescribeBlock` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_فروم_بارينت` | `pytest_describe.plugin.DescribeBlock.from_parent` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_فونكناميفيلتير` | `pytest_describe.plugin.DescribeBlock.funcnamefilter` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_كلاسناميفيلتير` | `pytest_describe.plugin.DescribeBlock.classnamefilter` | دالة |
| `بيتيست_ديسكريب_بلوجين_ديسكريب_بلوك_كوليكت` | `pytest_describe.plugin.DescribeBlock.collect` | دالة |
| `بيتيست_ديسكريب_بلوجين_ماك_مودول_فروم_فونكتيون` | `pytest_describe.plugin.make_module_from_function` | دالة |
| `بيتيست_ديسكريب_بلوجين_ماك_ينجيكتور_فيكستور` | `pytest_describe.plugin.make_injector_fixture` | دالة |
| `بيتيست_ديسكريب_بلوجين_هل_فونكتيون_ور_فيكستور` | `pytest_describe.plugin.is_function_or_fixture` | دالة |
| `بيتيست_ديسكريب_بلوجين_هل_فيكستور_فونكتيون_ديفينيتيون` | `pytest_describe.plugin.is_fixture_function_definition` | دالة |
| `بيتيست_ديسكريب_بلوجين_يفالوات_شاريد_بيهافيور` | `pytest_describe.plugin.evaluate_shared_behavior` | دالة |
| `بيتيست_ديسكريب_بلوجين_ينجيكت_ديسكريب_فيكستوريس` | `pytest_describe.plugin.inject_describe_fixtures` | دالة |
| `بيتيست_ديسكريب_شاريد_بيهافيس_ليك` | `pytest_describe.shared.behaves_like` | دالة |
| `بيتيست_ديسكريب_بلوجين_ينجيكتور_فيكستور_NAME` | `pytest_describe.plugin.INJECTOR_FIXTURE_NAME` | ثابت |
