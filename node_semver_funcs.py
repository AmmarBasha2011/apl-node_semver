"""مولّد تلقائياً — مكتبة node_semver لـ APL.

مكتبة nodesemver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nodesemver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NODE_SEMVER_FUNCS = {
    "نوديسيمفير_أدنى_ساتيسفينج": "nodesemver.min_satisfying",
    "نوديسيمفير_أقصى_ساتيسفينج": "nodesemver.max_satisfying",
    "نوديسيمفير_إلى_كومباراتورس": "nodesemver.to_comparators",
    "نوديسيمفير_اوتسيد": "nodesemver.outside",
    "نوديسيمفير_بارس": "nodesemver.parse",
    "نوديسيمفير_بارس_كومباراتور": "nodesemver.parse_comparator",
    "نوديسيمفير_تيست_ضبط": "nodesemver.test_set",
    "نوديسيمفير_جت": "nodesemver.gt",
    "نوديسيمفير_جت_2": "nodesemver.gte",
    "نوديسيمفير_رتر": "nodesemver.rtr",
    "نوديسيمفير_رتّب": "nodesemver.sort",
    "نوديسيمفير_رسورت": "nodesemver.rsort",
    "نوديسيمفير_ركومبار": "nodesemver.rcompare",
    "نوديسيمفير_ركومبار_يدينتيفيرس": "nodesemver.rcompare_identifiers",
    "نوديسيمفير_ريبلاك_تيلد": "nodesemver.replace_tilde",
    "نوديسيمفير_ريبلاك_تيلديس": "nodesemver.replace_tildes",
    "نوديسيمفير_ريبلاك_ستارس": "nodesemver.replace_stars",
    "نوديسيمفير_ريبلاك_كاريت": "nodesemver.replace_caret",
    "نوديسيمفير_ريبلاك_كاريتس": "nodesemver.replace_carets",
    "نوديسيمفير_ريبلاك_كسرانج": "nodesemver.replace_xrange",
    "نوديسيمفير_ريبلاك_كسرانجيس": "nodesemver.replace_xranges",
    "نوديسيمفير_ساتيسفيس": "nodesemver.satisfies",
    "نوديسيمفير_سيم_فير": "nodesemver.SemVer",
    "نوديسيمفير_سيم_فير_فورمات": "nodesemver.SemVer.format",
    "نوديسيمفير_سيم_فير_كومبار": "nodesemver.SemVer.compare",
    "نوديسيمفير_سيم_فير_كومبار_بر": "nodesemver.SemVer.compare_pre",
    "نوديسيمفير_سيم_فير_كومبار_ميكرو": "nodesemver.SemVer.compare_micro",
    "نوديسيمفير_سيم_فير_كومبار_مين": "nodesemver.SemVer.compare_main",
    "نوديسيمفير_سيم_فير_ينك": "nodesemver.SemVer.inc",
    "نوديسيمفير_سيمفير": "nodesemver.semver",
    "نوديسيمفير_فاليد": "nodesemver.valid",
    "نوديسيمفير_فاليد_مدى": "nodesemver.valid_range",
    "نوديسيمفير_قائمة_جلب": "nodesemver.list_get",
    "نوديسيمفير_كلين": "nodesemver.clean",
    "نوديسيمفير_كمب": "nodesemver.cmp",
    "نوديسيمفير_كومبار": "nodesemver.compare",
    "نوديسيمفير_كومبار_لوس": "nodesemver.compare_loose",
    "نوديسيمفير_كومبار_يدينتيفيرس": "nodesemver.compare_identifiers",
    "نوديسيمفير_كومباراتور": "nodesemver.Comparator",
    "نوديسيمفير_كومباراتور_2": "nodesemver.comparator",
    "نوديسيمفير_كومباراتور_بارس": "nodesemver.Comparator.parse",
    "نوديسيمفير_كومباراتور_تيست": "nodesemver.Comparator.test",
    "نوديسيمفير_لت": "nodesemver.lt",
    "نوديسيمفير_لت_2": "nodesemver.lte",
    "نوديسيمفير_لتر": "nodesemver.ltr",
    "نوديسيمفير_ماك_مدى": "nodesemver.make_range",
    "نوديسيمفير_مدى": "nodesemver.Range",
    "نوديسيمفير_مدى_بارس_مدى": "nodesemver.Range.parse_range",
    "نوديسيمفير_مدى_تيست": "nodesemver.Range.test",
    "نوديسيمفير_مدى_فورمات": "nodesemver.Range.format",
    "نوديسيمفير_نيق": "nodesemver.neq",
    "نوديسيمفير_هل_كس": "nodesemver.is_x",
    "نوديسيمفير_هيفين_ريبلاك": "nodesemver.hyphen_replace",
    "نوديسيمفير_يق": "nodesemver.eq",
    "نوديسيمفير_يكستيندليست": "nodesemver.Extendlist",
    "نوديسيمفير_ينفاليد_نوع_ينكلوديد": "nodesemver.InvalidTypeIncluded",
    "نوديسيمفير_ينك": "nodesemver.inc",
}

NODE_SEMVER_CONSTS = {
    "نوديسيمفير_BUILD": "nodesemver.BUILD",
    "نوديسيمفير_CARET": "nodesemver.CARET",
    "نوديسيمفير_FULL": "nodesemver.FULL",
    "نوديسيمفير_GTLT": "nodesemver.GTLT",
    "نوديسيمفير_LOOSE": "nodesemver.LOOSE",
    "نوديسيمفير_STAR": "nodesemver.STAR",
    "نوديسيمفير_TILDE": "nodesemver.TILDE",
    "نوديسيمفير_بريريليس": "nodesemver.PRERELEASE",
    "نوديسيمفير_بريريليسيدينتيفير": "nodesemver.PRERELEASEIDENTIFIER",
    "نوديسيمفير_بريريليسيدينتيفيرلوس": "nodesemver.PRERELEASEIDENTIFIERLOOSE",
    "نوديسيمفير_بريريليسيلوس": "nodesemver.PRERELEASELOOSE",
    "نوديسيمفير_بويلديدينتيفير": "nodesemver.BUILDIDENTIFIER",
    "نوديسيمفير_تيلديتريم": "nodesemver.TILDETRIM",
    "نوديسيمفير_تيلديلوس": "nodesemver.TILDELOOSE",
    "نوديسيمفير_ريكوفيريفيرسيونام": "nodesemver.RECOVERYVERSIONNAME",
    "نوديسيمفير_سيمفير_SPEC_فيرسيون": "nodesemver.SEMVER_SPEC_VERSION",
    "نوديسيمفير_فولبلين": "nodesemver.FULLPLAIN",
    "نوديسيمفير_كاريتريم": "nodesemver.CARETTRIM",
    "نوديسيمفير_كاريتلوس": "nodesemver.CARETLOOSE",
    "نوديسيمفير_كسرانج": "nodesemver.XRANGE",
    "نوديسيمفير_كسرانجيبلين": "nodesemver.XRANGEPLAIN",
    "نوديسيمفير_كسرانجيبلينلوس": "nodesemver.XRANGEPLAINLOOSE",
    "نوديسيمفير_كسرانجيدينتيفير": "nodesemver.XRANGEIDENTIFIER",
    "نوديسيمفير_كسرانجيدينتيفيرلوس": "nodesemver.XRANGEIDENTIFIERLOOSE",
    "نوديسيمفير_كسرانجيلوس": "nodesemver.XRANGELOOSE",
    "نوديسيمفير_كومباراتور_3": "nodesemver.COMPARATOR",
    "نوديسيمفير_كومباراتورتريم": "nodesemver.COMPARATORTRIM",
    "نوديسيمفير_كومباراتورلوس": "nodesemver.COMPARATORLOOSE",
    "نوديسيمفير_لوسيبلين": "nodesemver.LOOSEPLAIN",
    "نوديسيمفير_لونيتيلد": "nodesemver.LONETILDE",
    "نوديسيمفير_لونيكاريت": "nodesemver.LONECARET",
    "نوديسيمفير_مينفيرسيون": "nodesemver.MAINVERSION",
    "نوديسيمفير_مينفيرسيونلوس": "nodesemver.MAINVERSIONLOOSE",
    "نوديسيمفير_نوميريسيدينتيفير": "nodesemver.NUMERICIDENTIFIER",
    "نوديسيمفير_نوميريسيدينتيفيرلوس": "nodesemver.NUMERICIDENTIFIERLOOSE",
    "نوديسيمفير_نونوميريسيدينتيفير": "nodesemver.NONNUMERICIDENTIFIER",
    "نوديسيمفير_نونوميريسيدينتيفيربيجينونومبير": "nodesemver.NONNUMERICIDENTIFIERBEGINNONNUMBER",
    "نوديسيمفير_هيفينرانج": "nodesemver.HYPHENRANGE",
    "نوديسيمفير_هيفينرانجيلوس": "nodesemver.HYPHENRANGELOOSE",
}

IMPORT_MODULES = ['nodesemver']
IMPORT_CHECK = r"(?<![\w.])(?:nodesemver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NODE_SEMVER_HELP = [
    "# node_semver - مكتبة nodesemver للغة APL",
]

_NODE_SEMVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _node_semver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NODE_SEMVER_CONSTS:
        return NODE_SEMVER_CONSTS[word]
    if word in NODE_SEMVER_FUNCS:
        return NODE_SEMVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NODE_SEMVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NODE_SEMVER_TOKEN.sub(_node_semver_replace, text)
