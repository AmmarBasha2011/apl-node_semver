Last updated: 2026-12-04

# مكتبة node_semver للغة APL

مكتبة nodesemver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nodesemver`.

## التثبيت

```
عمار مكتبة تحميل node_semver
```

أو من داخل مشروعك:

```apl
استورد nodesemver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nodesemver`، فلازم تكون متسطبة:

```
pip install node-semver
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 57، الثوابت: 39).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوديسيمفير_أدنى_ساتيسفينج` | `nodesemver.min_satisfying` | دالة |
| `نوديسيمفير_أقصى_ساتيسفينج` | `nodesemver.max_satisfying` | دالة |
| `نوديسيمفير_إلى_كومباراتورس` | `nodesemver.to_comparators` | دالة |
| `نوديسيمفير_اوتسيد` | `nodesemver.outside` | دالة |
| `نوديسيمفير_بارس` | `nodesemver.parse` | دالة |
| `نوديسيمفير_بارس_كومباراتور` | `nodesemver.parse_comparator` | دالة |
| `نوديسيمفير_تيست_ضبط` | `nodesemver.test_set` | دالة |
| `نوديسيمفير_جت` | `nodesemver.gt` | دالة |
| `نوديسيمفير_جت_2` | `nodesemver.gte` | دالة |
| `نوديسيمفير_رتر` | `nodesemver.rtr` | دالة |
| `نوديسيمفير_رتّب` | `nodesemver.sort` | دالة |
| `نوديسيمفير_رسورت` | `nodesemver.rsort` | دالة |
| `نوديسيمفير_ركومبار` | `nodesemver.rcompare` | دالة |
| `نوديسيمفير_ركومبار_يدينتيفيرس` | `nodesemver.rcompare_identifiers` | دالة |
| `نوديسيمفير_ريبلاك_تيلد` | `nodesemver.replace_tilde` | دالة |
| `نوديسيمفير_ريبلاك_تيلديس` | `nodesemver.replace_tildes` | دالة |
| `نوديسيمفير_ريبلاك_ستارس` | `nodesemver.replace_stars` | دالة |
| `نوديسيمفير_ريبلاك_كاريت` | `nodesemver.replace_caret` | دالة |
| `نوديسيمفير_ريبلاك_كاريتس` | `nodesemver.replace_carets` | دالة |
| `نوديسيمفير_ريبلاك_كسرانج` | `nodesemver.replace_xrange` | دالة |
| `نوديسيمفير_ريبلاك_كسرانجيس` | `nodesemver.replace_xranges` | دالة |
| `نوديسيمفير_ساتيسفيس` | `nodesemver.satisfies` | دالة |
| `نوديسيمفير_سيم_فير` | `nodesemver.SemVer` | دالة |
| `نوديسيمفير_سيم_فير_فورمات` | `nodesemver.SemVer.format` | دالة |
| `نوديسيمفير_سيم_فير_كومبار` | `nodesemver.SemVer.compare` | دالة |
| `نوديسيمفير_سيم_فير_كومبار_بر` | `nodesemver.SemVer.compare_pre` | دالة |
| `نوديسيمفير_سيم_فير_كومبار_ميكرو` | `nodesemver.SemVer.compare_micro` | دالة |
| `نوديسيمفير_سيم_فير_كومبار_مين` | `nodesemver.SemVer.compare_main` | دالة |
| `نوديسيمفير_سيم_فير_ينك` | `nodesemver.SemVer.inc` | دالة |
| `نوديسيمفير_سيمفير` | `nodesemver.semver` | دالة |
| `نوديسيمفير_فاليد` | `nodesemver.valid` | دالة |
| `نوديسيمفير_فاليد_مدى` | `nodesemver.valid_range` | دالة |
| `نوديسيمفير_قائمة_جلب` | `nodesemver.list_get` | دالة |
| `نوديسيمفير_كلين` | `nodesemver.clean` | دالة |
| `نوديسيمفير_كمب` | `nodesemver.cmp` | دالة |
| `نوديسيمفير_كومبار` | `nodesemver.compare` | دالة |
| `نوديسيمفير_كومبار_لوس` | `nodesemver.compare_loose` | دالة |
| `نوديسيمفير_كومبار_يدينتيفيرس` | `nodesemver.compare_identifiers` | دالة |
| `نوديسيمفير_كومباراتور` | `nodesemver.Comparator` | دالة |
| `نوديسيمفير_كومباراتور_2` | `nodesemver.comparator` | دالة |
| `نوديسيمفير_كومباراتور_بارس` | `nodesemver.Comparator.parse` | دالة |
| `نوديسيمفير_كومباراتور_تيست` | `nodesemver.Comparator.test` | دالة |
| `نوديسيمفير_لت` | `nodesemver.lt` | دالة |
| `نوديسيمفير_لت_2` | `nodesemver.lte` | دالة |
| `نوديسيمفير_لتر` | `nodesemver.ltr` | دالة |
| `نوديسيمفير_ماك_مدى` | `nodesemver.make_range` | دالة |
| `نوديسيمفير_مدى` | `nodesemver.Range` | دالة |
| `نوديسيمفير_مدى_بارس_مدى` | `nodesemver.Range.parse_range` | دالة |
| `نوديسيمفير_مدى_تيست` | `nodesemver.Range.test` | دالة |
| `نوديسيمفير_مدى_فورمات` | `nodesemver.Range.format` | دالة |
| `نوديسيمفير_نيق` | `nodesemver.neq` | دالة |
| `نوديسيمفير_هل_كس` | `nodesemver.is_x` | دالة |
| `نوديسيمفير_هيفين_ريبلاك` | `nodesemver.hyphen_replace` | دالة |
| `نوديسيمفير_يق` | `nodesemver.eq` | دالة |
| `نوديسيمفير_يكستيندليست` | `nodesemver.Extendlist` | دالة |
| `نوديسيمفير_ينفاليد_نوع_ينكلوديد` | `nodesemver.InvalidTypeIncluded` | دالة |
| `نوديسيمفير_ينك` | `nodesemver.inc` | دالة |
| `نوديسيمفير_BUILD` | `nodesemver.BUILD` | ثابت |
| `نوديسيمفير_CARET` | `nodesemver.CARET` | ثابت |
| `نوديسيمفير_FULL` | `nodesemver.FULL` | ثابت |
| `نوديسيمفير_GTLT` | `nodesemver.GTLT` | ثابت |
| `نوديسيمفير_LOOSE` | `nodesemver.LOOSE` | ثابت |
| `نوديسيمفير_STAR` | `nodesemver.STAR` | ثابت |
| `نوديسيمفير_TILDE` | `nodesemver.TILDE` | ثابت |
| `نوديسيمفير_بريريليس` | `nodesemver.PRERELEASE` | ثابت |
| `نوديسيمفير_بريريليسيدينتيفير` | `nodesemver.PRERELEASEIDENTIFIER` | ثابت |
| `نوديسيمفير_بريريليسيدينتيفيرلوس` | `nodesemver.PRERELEASEIDENTIFIERLOOSE` | ثابت |
| `نوديسيمفير_بريريليسيلوس` | `nodesemver.PRERELEASELOOSE` | ثابت |
| `نوديسيمفير_بويلديدينتيفير` | `nodesemver.BUILDIDENTIFIER` | ثابت |
| `نوديسيمفير_تيلديتريم` | `nodesemver.TILDETRIM` | ثابت |
| `نوديسيمفير_تيلديلوس` | `nodesemver.TILDELOOSE` | ثابت |
| `نوديسيمفير_ريكوفيريفيرسيونام` | `nodesemver.RECOVERYVERSIONNAME` | ثابت |
| `نوديسيمفير_سيمفير_SPEC_فيرسيون` | `nodesemver.SEMVER_SPEC_VERSION` | ثابت |
| `نوديسيمفير_فولبلين` | `nodesemver.FULLPLAIN` | ثابت |
| `نوديسيمفير_كاريتريم` | `nodesemver.CARETTRIM` | ثابت |
| `نوديسيمفير_كاريتلوس` | `nodesemver.CARETLOOSE` | ثابت |
| `نوديسيمفير_كسرانج` | `nodesemver.XRANGE` | ثابت |
| `نوديسيمفير_كسرانجيبلين` | `nodesemver.XRANGEPLAIN` | ثابت |
| `نوديسيمفير_كسرانجيبلينلوس` | `nodesemver.XRANGEPLAINLOOSE` | ثابت |
| `نوديسيمفير_كسرانجيدينتيفير` | `nodesemver.XRANGEIDENTIFIER` | ثابت |
| `نوديسيمفير_كسرانجيدينتيفيرلوس` | `nodesemver.XRANGEIDENTIFIERLOOSE` | ثابت |
| `نوديسيمفير_كسرانجيلوس` | `nodesemver.XRANGELOOSE` | ثابت |
| `نوديسيمفير_كومباراتور_3` | `nodesemver.COMPARATOR` | ثابت |
| `نوديسيمفير_كومباراتورتريم` | `nodesemver.COMPARATORTRIM` | ثابت |
| `نوديسيمفير_كومباراتورلوس` | `nodesemver.COMPARATORLOOSE` | ثابت |
| `نوديسيمفير_لوسيبلين` | `nodesemver.LOOSEPLAIN` | ثابت |
| `نوديسيمفير_لونيتيلد` | `nodesemver.LONETILDE` | ثابت |
| `نوديسيمفير_لونيكاريت` | `nodesemver.LONECARET` | ثابت |
| `نوديسيمفير_مينفيرسيون` | `nodesemver.MAINVERSION` | ثابت |
| `نوديسيمفير_مينفيرسيونلوس` | `nodesemver.MAINVERSIONLOOSE` | ثابت |
| `نوديسيمفير_نوميريسيدينتيفير` | `nodesemver.NUMERICIDENTIFIER` | ثابت |
| `نوديسيمفير_نوميريسيدينتيفيرلوس` | `nodesemver.NUMERICIDENTIFIERLOOSE` | ثابت |
| `نوديسيمفير_نونوميريسيدينتيفير` | `nodesemver.NONNUMERICIDENTIFIER` | ثابت |
| `نوديسيمفير_نونوميريسيدينتيفيربيجينونومبير` | `nodesemver.NONNUMERICIDENTIFIERBEGINNONNUMBER` | ثابت |
| `نوديسيمفير_هيفينرانج` | `nodesemver.HYPHENRANGE` | ثابت |
| `نوديسيمفير_هيفينرانجيلوس` | `nodesemver.HYPHENRANGELOOSE` | ثابت |
