"""مولّد تلقائياً — مكتبة book_match لـ APL.

مكتبة book_match للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية book_match، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOOK_MATCH_FUNCS = {
    "بوك_طابق_باتش_بروسيسور_باتش_ماتشير": "book_match.batch.processor.BatchMatcher",
    "بوك_طابق_باتش_بروسيسور_باتش_ماتشير_جد_مطابقات": "book_match.batch.processor.BatchMatcher.find_matches",
    "بوك_طابق_باتش_بروسيسور_باتش_ماتشير_ديدوبليكات": "book_match.batch.processor.BatchMatcher.deduplicate",
    "بوك_طابق_باتش_بروسيسور_باتش_ماتشير_لينك": "book_match.batch.processor.BatchMatcher.link",
    "بوك_طابق_باتش_بلوكينج_ISBN_13_بريفيكس": "book_match.batch.blocking.ISBN13Prefix",
    "بوك_طابق_باتش_بلوكينج_ISBN_13_بريفيكس_بلوكينج_مفتاح": "book_match.batch.blocking.ISBN13Prefix.blocking_key",
    "بوك_طابق_باتش_بلوكينج_أول_اوثور_سورنام": "book_match.batch.blocking.FirstAuthorSurname",
    "بوك_طابق_باتش_بلوكينج_أول_اوثور_سورنام_بلوكينج_مفتاح": "book_match.batch.blocking.FirstAuthorSurname.blocking_key",
    "بوك_طابق_باتش_بلوكينج_بلوكينج_رول": "book_match.batch.blocking.BlockingRule",
    "بوك_طابق_باتش_بلوكينج_بلوكينج_رول_بلوكينج_مفتاح": "book_match.batch.blocking.BlockingRule.blocking_key",
    "بوك_طابق_باتش_بلوكينج_تيتل_أول_كلمة": "book_match.batch.blocking.TitleFirstWord",
    "بوك_طابق_باتش_بلوكينج_تيتل_أول_كلمة_بلوكينج_مفتاح": "book_match.batch.blocking.TitleFirstWord.blocking_key",
    "بوك_طابق_باتش_بلوكينج_تيتل_بريفيكس": "book_match.batch.blocking.TitlePrefix",
    "بوك_طابق_باتش_بلوكينج_تيتل_بريفيكس_بلوكينج_مفتاح": "book_match.batch.blocking.TitlePrefix.blocking_key",
    "بوك_طابق_باتش_بلوكينج_سنة_مدى": "book_match.batch.blocking.YearRange",
    "بوك_طابق_باتش_بلوكينج_سنة_مدى_بلوكينج_مفتاح": "book_match.batch.blocking.YearRange.blocking_key",
    "بوك_طابق_باتش_بلوكينج_كومبوسيت_بلوك": "book_match.batch.blocking.CompositeBlock",
    "بوك_طابق_باتش_بلوكينج_كومبوسيت_بلوك_بلوكينج_مفتاح": "book_match.batch.blocking.CompositeBlock.blocking_key",
    "بوك_طابق_باتش_بلوكينج_لانجواج_بلوك": "book_match.batch.blocking.LanguageBlock",
    "بوك_طابق_باتش_بلوكينج_لانجواج_بلوك_بلوكينج_مفتاح": "book_match.batch.blocking.LanguageBlock.blocking_key",
    "بوك_طابق_ساورسيس_أساس_أساس_ساورك": "book_match.sources.base.BaseSource",
    "بوك_طابق_ساورسيس_أساس_أساس_ساورك_سيرتش": "book_match.sources.base.BaseSource.search",
    "بوك_طابق_ساورسيس_أساس_أساس_ساورك_فيتش_حسب_يد": "book_match.sources.base.BaseSource.fetch_by_id",
    "بوك_طابق_ساورسيس_أساس_أساس_ساورك_فيتش_حسب_يسبن": "book_match.sources.base.BaseSource.fetch_by_isbn",
    "بوك_طابق_ساورسيس_أساس_ميتاداتا_ساورك": "book_match.sources.base.MetadataSource",
    "بوك_طابق_ساورسيس_أساس_ميتاداتا_ساورك_سيرتش": "book_match.sources.base.MetadataSource.search",
    "بوك_طابق_ساورسيس_أساس_ميتاداتا_ساورك_فيتش_حسب_يسبن": "book_match.sources.base.MetadataSource.fetch_by_isbn",
    "بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك": "book_match.sources.google_books.GoogleBooksSource",
    "بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_أغلق": "book_match.sources.google_books.GoogleBooksSource.close",
    "بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_سيرتش": "book_match.sources.google_books.GoogleBooksSource.search",
    "بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_فيتش_حسب_يد": "book_match.sources.google_books.GoogleBooksSource.fetch_by_id",
    "بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_فيتش_حسب_يسبن": "book_match.sources.google_books.GoogleBooksSource.fetch_by_isbn",
    "بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير": "book_match.sources.resolver.BookResolver",
    "بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_أغلق": "book_match.sources.resolver.BookResolver.close",
    "بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف": "book_match.sources.resolver.BookResolver.resolve",
    "بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف_باتش": "book_match.sources.resolver.BookResolver.resolve_batch",
    "بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف_حسب_يسبن": "book_match.sources.resolver.BookResolver.resolve_by_isbn",
    "بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف_ويث_دياجنوستيكس": "book_match.sources.resolver.BookResolver.resolve_with_diagnostics",
    "بوك_طابق_ساورسيس_ريسولفير_ريسولف_ستراتيجي": "book_match.sources.resolver.ResolveStrategy",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك": "book_match.sources.openlibrary.OpenLibrarySource",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_أغلق": "book_match.sources.openlibrary.OpenLibrarySource.close",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_سيرتش": "book_match.sources.openlibrary.OpenLibrarySource.search",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_فيتش_حسب_يد": "book_match.sources.openlibrary.OpenLibrarySource.fetch_by_id",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_فيتش_حسب_يسبن": "book_match.sources.openlibrary.OpenLibrarySource.fetch_by_isbn",
    "بوك_طابق_كلي_كمد_ديدوب": "book_match.cli.cmd_dedup",
    "بوك_طابق_كلي_كمد_طابق": "book_match.cli.cmd_match",
    "بوك_طابق_كلي_كمد_لينك": "book_match.cli.cmd_link",
    "بوك_طابق_كلي_مين": "book_match.cli.main",
    "بوك_طابق_كور_أنواع_باتش_بروجريس": "book_match.core.types.BatchProgress",
    "بوك_طابق_كور_أنواع_بوك": "book_match.core.types.Book",
    "بوك_طابق_كور_أنواع_بوك_ويث_وبداتيس": "book_match.core.types.Book.with_updates",
    "بوك_طابق_كور_أنواع_ريسولف_اوتكوم": "book_match.core.types.ResolveOutcome",
    "بوك_طابق_كور_أنواع_ساورك_دياجنوستيك": "book_match.core.types.SourceDiagnostic",
    "بوك_طابق_كور_أنواع_ساورك_ستاتوس": "book_match.core.types.SourceStatus",
    "بوك_طابق_كور_أنواع_سيرتش_كويري": "book_match.core.types.SearchQuery",
    "بوك_طابق_كور_أنواع_سيرتش_كويري_فروم_بوك": "book_match.core.types.SearchQuery.from_book",
    "بوك_طابق_كور_أنواع_طابق_عامل": "book_match.core.types.MatchFactor",
    "بوك_طابق_كور_أنواع_طابق_فيرديكت": "book_match.core.types.MatchVerdict",
    "بوك_طابق_كور_أنواع_طابق_كيند": "book_match.core.types.MatchKind",
    "بوك_طابق_كور_أنواع_طابق_نتيجة": "book_match.core.types.MatchResult",
    "بوك_طابق_كور_أنواع_طابق_نتيجة_جلب_عامل": "book_match.core.types.MatchResult.get_factor",
    "بوك_طابق_كور_إعداد_باتش_إعداد": "book_match.core.config.BatchConfig",
    "بوك_طابق_كور_إعداد_باتش_إعداد_ثوراوغ": "book_match.core.config.BatchConfig.thorough",
    "بوك_طابق_كور_إعداد_باتش_إعداد_فاست": "book_match.core.config.BatchConfig.fast",
    "بوك_طابق_كور_إعداد_ساورك_إعداد": "book_match.core.config.SourceConfig",
    "بوك_طابق_كور_إعداد_طابق_إعداد": "book_match.core.config.MatchConfig",
    "بوك_طابق_كور_إعداد_طابق_إعداد_صارم": "book_match.core.config.MatchConfig.strict",
    "بوك_طابق_كور_إعداد_طابق_إعداد_لينينت": "book_match.core.config.MatchConfig.lenient",
    "بوك_طابق_كور_إعداد_طابق_إعداد_يسبن_فقط": "book_match.core.config.MatchConfig.isbn_only",
    "بوك_طابق_كور_يكسيبتيونس_ISBN_خطأ": "book_match.core.exceptions.ISBNError",
    "بوك_طابق_كور_يكسيبتيونس_باتش_خطأ": "book_match.core.exceptions.BatchError",
    "بوك_طابق_كور_يكسيبتيونس_بلوكينج_خطأ": "book_match.core.exceptions.BlockingError",
    "بوك_طابق_كور_يكسيبتيونس_بوك_طابق_خطأ": "book_match.core.exceptions.BookMatchError",
    "بوك_طابق_كور_يكسيبتيونس_ساورك_خطأ": "book_match.core.exceptions.SourceError",
    "بوك_طابق_كور_يكسيبتيونس_ساورك_ريكويست_خطأ": "book_match.core.exceptions.SourceRequestError",
    "بوك_طابق_كور_يكسيبتيونس_ساورك_معدل_حد_خطأ": "book_match.core.exceptions.SourceRateLimitError",
    "بوك_طابق_كور_يكسيبتيونس_ساورك_نوت_فاوند_خطأ": "book_match.core.exceptions.SourceNotFoundError",
    "بوك_طابق_كور_يكسيبتيونس_كونفيجوراتيون_خطأ": "book_match.core.exceptions.ConfigurationError",
    "بوك_طابق_كور_يكسيبتيونس_ينفاليد_ISBN_خطأ": "book_match.core.exceptions.InvalidISBNError",
    "بوك_طابق_ماتشينج_سيميلاريتي_بارتيال_راتيو": "book_match.matching.similarity.partial_ratio",
    "بوك_طابق_ماتشينج_سيميلاريتي_توكين_رتّب_راتيو": "book_match.matching.similarity.token_sort_ratio",
    "بوك_طابق_ماتشينج_سيميلاريتي_توكين_ضبط_راتيو": "book_match.matching.similarity.token_set_ratio",
    "بوك_طابق_ماتشينج_سيميلاريتي_جارو_سيميلاريتي": "book_match.matching.similarity.jaro_similarity",
    "بوك_طابق_ماتشينج_سيميلاريتي_جارو_وينكلير_سيميلاريتي": "book_match.matching.similarity.jaro_winkler_similarity",
    "بوك_طابق_ماتشينج_سيميلاريتي_كويك_راتيو": "book_match.matching.similarity.quick_ratio",
    "بوك_طابق_ماتشينج_سيميلاريتي_هيبريد_سيميلاريتي": "book_match.matching.similarity.hybrid_similarity",
    "بوك_طابق_ماتشينج_سيميلاريتي_ويغتيد_راتيو": "book_match.matching.similarity.weighted_ratio",
    "بوك_طابق_ماتشينج_نورماليزيرس_ستريب_سوبتيتل": "book_match.matching.normalizers.strip_subtitle",
    "بوك_طابق_ماتشينج_نورماليزيرس_ستريب_سيريس_ماركيرس": "book_match.matching.normalizers.strip_series_markers",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_اوثور": "book_match.matching.normalizers.normalize_author",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_اوثور_قائمة": "book_match.matching.normalizers.normalize_author_list",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_اوثورس": "book_match.matching.normalizers.normalize_authors",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_بوبليشير": "book_match.matching.normalizers.normalize_publisher",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_تيتل": "book_match.matching.normalizers.normalize_title",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_لانجواج": "book_match.matching.normalizers.normalize_language",
    "بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_نص": "book_match.matching.normalizers.normalize_text",
    "بوك_طابق_ماتشينج_نورماليزيرس_يكستراكت_سيريس_معلومات": "book_match.matching.normalizers.extract_series_info",
    "بوك_طابق_ماتشينج_يكسبلينير_جينيرات_شورت_يكسبلاناتيون": "book_match.matching.explainer.generate_short_explanation",
    "بوك_طابق_ماتشينج_يكسبلينير_جينيرات_يكسبلاناتيون": "book_match.matching.explainer.generate_explanation",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_اوثور_عامل": "book_match.matching.explainer.explain_author_factor",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_بوبليشير_عامل": "book_match.matching.explainer.explain_publisher_factor",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_تيتل_عامل": "book_match.matching.explainer.explain_title_factor",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_سنة_عامل": "book_match.matching.explainer.explain_year_factor",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_عامل": "book_match.matching.explainer.explain_factor",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_لانجواج_عامل": "book_match.matching.explainer.explain_language_factor",
    "بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_يسبن_عامل": "book_match.matching.explainer.explain_isbn_factor",
    "بوك_طابق_ماتشينج_ينجين_بوك_ماتشير": "book_match.matching.engine.BookMatcher",
    "بوك_طابق_ماتشينج_ينجين_بوك_ماتشير_طابق": "book_match.matching.engine.BookMatcher.match",
    "بوك_طابق_ماتشينج_ينجين_بوك_ماتشير_طابق_كثير": "book_match.matching.engine.BookMatcher.match_many",
    "بوك_طابق_ماتشينج_ينجين_بوك_ماتشير_كويك_سكور": "book_match.matching.engine.BookMatcher.quick_score",
    "بوك_طابق_يسبن_فاليدات_فاليدات_يسبن": "book_match.isbn.validate.validate_isbn",
    "بوك_طابق_يسبن_فاليدات_كالكولات_يسبن_10_تشيكسوم": "book_match.isbn.validate.calculate_isbn10_checksum",
    "بوك_طابق_يسبن_فاليدات_كالكولات_يسبن_13_تشيكسوم": "book_match.isbn.validate.calculate_isbn13_checksum",
    "بوك_طابق_يسبن_فاليدات_هل_فاليد_يسبن": "book_match.isbn.validate.is_valid_isbn",
    "بوك_طابق_يسبن_فاليدات_هل_فاليد_يسبن_10": "book_match.isbn.validate.is_valid_isbn10",
    "بوك_طابق_يسبن_فاليدات_هل_فاليد_يسبن_13": "book_match.isbn.validate.is_valid_isbn13",
    "بوك_طابق_يسبن_كومبار_كومبار_يسبنس": "book_match.isbn.compare.compare_isbns",
    "بوك_طابق_يسبن_كومبار_يسبن_طابق_سكور": "book_match.isbn.compare.isbn_match_score",
    "بوك_طابق_يسبن_كونفيرت_نورماليز_إلى_يسبن_13": "book_match.isbn.convert.normalize_to_isbn13",
    "بوك_طابق_يسبن_كونفيرت_يسبن_10_إلى_يسبن_13": "book_match.isbn.convert.isbn10_to_isbn13",
    "بوك_طابق_يسبن_كونفيرت_يسبن_13_إلى_يسبن_10": "book_match.isbn.convert.isbn13_to_isbn10",
    "بوك_طابق_يسبن_نورماليز_فورمات_يسبن": "book_match.isbn.normalize.format_isbn",
    "بوك_طابق_يسبن_نورماليز_نورماليز_يسبن": "book_match.isbn.normalize.normalize_isbn",
    "بوك_طابق_يسبن_نورماليز_يكستراكت_يسبنس": "book_match.isbn.normalize.extract_isbns",
}

BOOK_MATCH_CONSTS = {
    "بوك_طابق_باتش_بروسيسور_TYPE_تشيكينج": "book_match.batch.processor.TYPE_CHECKING",
    "بوك_طابق_باتش_بلوكينج_TYPE_تشيكينج": "book_match.batch.blocking.TYPE_CHECKING",
    "بوك_طابق_ساورسيس_أساس_TYPE_تشيكينج": "book_match.sources.base.TYPE_CHECKING",
    "بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_BASE_URL": "book_match.sources.google_books.GoogleBooksSource.BASE_URL",
    "بوك_طابق_ساورسيس_ريسولفير_TYPE_تشيكينج": "book_match.sources.resolver.TYPE_CHECKING",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_BASE_URL": "book_match.sources.openlibrary.OpenLibrarySource.BASE_URL",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_ISBN_URL": "book_match.sources.openlibrary.OpenLibrarySource.ISBN_URL",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_WORKS_URL": "book_match.sources.openlibrary.OpenLibrarySource.WORKS_URL",
    "بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_سيرتش_URL": "book_match.sources.openlibrary.OpenLibrarySource.SEARCH_URL",
    "بوك_طابق_ماتشينج_ينجين_MAX_اوثورس": "book_match.matching.engine.MAX_AUTHORS",
    "بوك_طابق_ماتشينج_ينجين_TYPE_تشيكينج": "book_match.matching.engine.TYPE_CHECKING",
}

IMPORT_MODULES = ['book_match', 'book_match.batch.blocking', 'book_match.batch.processor', 'book_match.cli', 'book_match.core.config', 'book_match.core.exceptions', 'book_match.core.types', 'book_match.isbn.compare', 'book_match.isbn.convert', 'book_match.isbn.normalize', 'book_match.isbn.validate', 'book_match.matching.engine', 'book_match.matching.explainer', 'book_match.matching.normalizers', 'book_match.matching.similarity', 'book_match.sources.base', 'book_match.sources.google_books', 'book_match.sources.openlibrary', 'book_match.sources.resolver']
IMPORT_CHECK = r"(?<![\w.])(?:book_match)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOOK_MATCH_HELP = [
    "# book_match - مكتبة book_match للغة APL",
]

_BOOK_MATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _book_match_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOOK_MATCH_CONSTS:
        return BOOK_MATCH_CONSTS[word]
    if word in BOOK_MATCH_FUNCS:
        return BOOK_MATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOOK_MATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOOK_MATCH_TOKEN.sub(_book_match_replace, text)
