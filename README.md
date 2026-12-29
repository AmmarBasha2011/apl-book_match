Last updated: 2026-12-08

# مكتبة book_match للغة APL

مكتبة book_match للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `book_match`.

## التثبيت

```
عمار مكتبة تحميل book_match
```

أو من داخل مشروعك:

```apl
استورد book_match
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `book_match`، فلازم تكون متسطبة:

```
pip install book-match
```

## الكلمات اللي بتضيفها

**135 عنصراً عربياً** (الدوال: 124، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوك_طابق_باتش_بروسيسور_باتش_ماتشير` | `book_match.batch.processor.BatchMatcher` | دالة |
| `بوك_طابق_باتش_بروسيسور_باتش_ماتشير_جد_مطابقات` | `book_match.batch.processor.BatchMatcher.find_matches` | دالة |
| `بوك_طابق_باتش_بروسيسور_باتش_ماتشير_ديدوبليكات` | `book_match.batch.processor.BatchMatcher.deduplicate` | دالة |
| `بوك_طابق_باتش_بروسيسور_باتش_ماتشير_لينك` | `book_match.batch.processor.BatchMatcher.link` | دالة |
| `بوك_طابق_باتش_بلوكينج_ISBN_13_بريفيكس` | `book_match.batch.blocking.ISBN13Prefix` | دالة |
| `بوك_طابق_باتش_بلوكينج_ISBN_13_بريفيكس_بلوكينج_مفتاح` | `book_match.batch.blocking.ISBN13Prefix.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_أول_اوثور_سورنام` | `book_match.batch.blocking.FirstAuthorSurname` | دالة |
| `بوك_طابق_باتش_بلوكينج_أول_اوثور_سورنام_بلوكينج_مفتاح` | `book_match.batch.blocking.FirstAuthorSurname.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_بلوكينج_رول` | `book_match.batch.blocking.BlockingRule` | دالة |
| `بوك_طابق_باتش_بلوكينج_بلوكينج_رول_بلوكينج_مفتاح` | `book_match.batch.blocking.BlockingRule.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_تيتل_أول_كلمة` | `book_match.batch.blocking.TitleFirstWord` | دالة |
| `بوك_طابق_باتش_بلوكينج_تيتل_أول_كلمة_بلوكينج_مفتاح` | `book_match.batch.blocking.TitleFirstWord.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_تيتل_بريفيكس` | `book_match.batch.blocking.TitlePrefix` | دالة |
| `بوك_طابق_باتش_بلوكينج_تيتل_بريفيكس_بلوكينج_مفتاح` | `book_match.batch.blocking.TitlePrefix.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_سنة_مدى` | `book_match.batch.blocking.YearRange` | دالة |
| `بوك_طابق_باتش_بلوكينج_سنة_مدى_بلوكينج_مفتاح` | `book_match.batch.blocking.YearRange.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_كومبوسيت_بلوك` | `book_match.batch.blocking.CompositeBlock` | دالة |
| `بوك_طابق_باتش_بلوكينج_كومبوسيت_بلوك_بلوكينج_مفتاح` | `book_match.batch.blocking.CompositeBlock.blocking_key` | دالة |
| `بوك_طابق_باتش_بلوكينج_لانجواج_بلوك` | `book_match.batch.blocking.LanguageBlock` | دالة |
| `بوك_طابق_باتش_بلوكينج_لانجواج_بلوك_بلوكينج_مفتاح` | `book_match.batch.blocking.LanguageBlock.blocking_key` | دالة |
| `بوك_طابق_ساورسيس_أساس_أساس_ساورك` | `book_match.sources.base.BaseSource` | دالة |
| `بوك_طابق_ساورسيس_أساس_أساس_ساورك_سيرتش` | `book_match.sources.base.BaseSource.search` | دالة |
| `بوك_طابق_ساورسيس_أساس_أساس_ساورك_فيتش_حسب_يد` | `book_match.sources.base.BaseSource.fetch_by_id` | دالة |
| `بوك_طابق_ساورسيس_أساس_أساس_ساورك_فيتش_حسب_يسبن` | `book_match.sources.base.BaseSource.fetch_by_isbn` | دالة |
| `بوك_طابق_ساورسيس_أساس_ميتاداتا_ساورك` | `book_match.sources.base.MetadataSource` | دالة |
| `بوك_طابق_ساورسيس_أساس_ميتاداتا_ساورك_سيرتش` | `book_match.sources.base.MetadataSource.search` | دالة |
| `بوك_طابق_ساورسيس_أساس_ميتاداتا_ساورك_فيتش_حسب_يسبن` | `book_match.sources.base.MetadataSource.fetch_by_isbn` | دالة |
| `بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك` | `book_match.sources.google_books.GoogleBooksSource` | دالة |
| `بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_أغلق` | `book_match.sources.google_books.GoogleBooksSource.close` | دالة |
| `بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_سيرتش` | `book_match.sources.google_books.GoogleBooksSource.search` | دالة |
| `بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_فيتش_حسب_يد` | `book_match.sources.google_books.GoogleBooksSource.fetch_by_id` | دالة |
| `بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_فيتش_حسب_يسبن` | `book_match.sources.google_books.GoogleBooksSource.fetch_by_isbn` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير` | `book_match.sources.resolver.BookResolver` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_أغلق` | `book_match.sources.resolver.BookResolver.close` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف` | `book_match.sources.resolver.BookResolver.resolve` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف_باتش` | `book_match.sources.resolver.BookResolver.resolve_batch` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف_حسب_يسبن` | `book_match.sources.resolver.BookResolver.resolve_by_isbn` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_بوك_ريسولفير_ريسولف_ويث_دياجنوستيكس` | `book_match.sources.resolver.BookResolver.resolve_with_diagnostics` | دالة |
| `بوك_طابق_ساورسيس_ريسولفير_ريسولف_ستراتيجي` | `book_match.sources.resolver.ResolveStrategy` | دالة |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك` | `book_match.sources.openlibrary.OpenLibrarySource` | دالة |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_أغلق` | `book_match.sources.openlibrary.OpenLibrarySource.close` | دالة |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_سيرتش` | `book_match.sources.openlibrary.OpenLibrarySource.search` | دالة |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_فيتش_حسب_يد` | `book_match.sources.openlibrary.OpenLibrarySource.fetch_by_id` | دالة |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_فيتش_حسب_يسبن` | `book_match.sources.openlibrary.OpenLibrarySource.fetch_by_isbn` | دالة |
| `بوك_طابق_كلي_كمد_ديدوب` | `book_match.cli.cmd_dedup` | دالة |
| `بوك_طابق_كلي_كمد_طابق` | `book_match.cli.cmd_match` | دالة |
| `بوك_طابق_كلي_كمد_لينك` | `book_match.cli.cmd_link` | دالة |
| `بوك_طابق_كلي_مين` | `book_match.cli.main` | دالة |
| `بوك_طابق_كور_أنواع_باتش_بروجريس` | `book_match.core.types.BatchProgress` | دالة |
| `بوك_طابق_كور_أنواع_بوك` | `book_match.core.types.Book` | دالة |
| `بوك_طابق_كور_أنواع_بوك_ويث_وبداتيس` | `book_match.core.types.Book.with_updates` | دالة |
| `بوك_طابق_كور_أنواع_ريسولف_اوتكوم` | `book_match.core.types.ResolveOutcome` | دالة |
| `بوك_طابق_كور_أنواع_ساورك_دياجنوستيك` | `book_match.core.types.SourceDiagnostic` | دالة |
| `بوك_طابق_كور_أنواع_ساورك_ستاتوس` | `book_match.core.types.SourceStatus` | دالة |
| `بوك_طابق_كور_أنواع_سيرتش_كويري` | `book_match.core.types.SearchQuery` | دالة |
| `بوك_طابق_كور_أنواع_سيرتش_كويري_فروم_بوك` | `book_match.core.types.SearchQuery.from_book` | دالة |
| `بوك_طابق_كور_أنواع_طابق_عامل` | `book_match.core.types.MatchFactor` | دالة |
| `بوك_طابق_كور_أنواع_طابق_فيرديكت` | `book_match.core.types.MatchVerdict` | دالة |
| `بوك_طابق_كور_أنواع_طابق_كيند` | `book_match.core.types.MatchKind` | دالة |
| `بوك_طابق_كور_أنواع_طابق_نتيجة` | `book_match.core.types.MatchResult` | دالة |
| `بوك_طابق_كور_أنواع_طابق_نتيجة_جلب_عامل` | `book_match.core.types.MatchResult.get_factor` | دالة |
| `بوك_طابق_كور_إعداد_باتش_إعداد` | `book_match.core.config.BatchConfig` | دالة |
| `بوك_طابق_كور_إعداد_باتش_إعداد_ثوراوغ` | `book_match.core.config.BatchConfig.thorough` | دالة |
| `بوك_طابق_كور_إعداد_باتش_إعداد_فاست` | `book_match.core.config.BatchConfig.fast` | دالة |
| `بوك_طابق_كور_إعداد_ساورك_إعداد` | `book_match.core.config.SourceConfig` | دالة |
| `بوك_طابق_كور_إعداد_طابق_إعداد` | `book_match.core.config.MatchConfig` | دالة |
| `بوك_طابق_كور_إعداد_طابق_إعداد_صارم` | `book_match.core.config.MatchConfig.strict` | دالة |
| `بوك_طابق_كور_إعداد_طابق_إعداد_لينينت` | `book_match.core.config.MatchConfig.lenient` | دالة |
| `بوك_طابق_كور_إعداد_طابق_إعداد_يسبن_فقط` | `book_match.core.config.MatchConfig.isbn_only` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_ISBN_خطأ` | `book_match.core.exceptions.ISBNError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_باتش_خطأ` | `book_match.core.exceptions.BatchError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_بلوكينج_خطأ` | `book_match.core.exceptions.BlockingError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_بوك_طابق_خطأ` | `book_match.core.exceptions.BookMatchError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_ساورك_خطأ` | `book_match.core.exceptions.SourceError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_ساورك_ريكويست_خطأ` | `book_match.core.exceptions.SourceRequestError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_ساورك_معدل_حد_خطأ` | `book_match.core.exceptions.SourceRateLimitError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_ساورك_نوت_فاوند_خطأ` | `book_match.core.exceptions.SourceNotFoundError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_كونفيجوراتيون_خطأ` | `book_match.core.exceptions.ConfigurationError` | دالة |
| `بوك_طابق_كور_يكسيبتيونس_ينفاليد_ISBN_خطأ` | `book_match.core.exceptions.InvalidISBNError` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_بارتيال_راتيو` | `book_match.matching.similarity.partial_ratio` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_توكين_رتّب_راتيو` | `book_match.matching.similarity.token_sort_ratio` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_توكين_ضبط_راتيو` | `book_match.matching.similarity.token_set_ratio` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_جارو_سيميلاريتي` | `book_match.matching.similarity.jaro_similarity` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_جارو_وينكلير_سيميلاريتي` | `book_match.matching.similarity.jaro_winkler_similarity` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_كويك_راتيو` | `book_match.matching.similarity.quick_ratio` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_هيبريد_سيميلاريتي` | `book_match.matching.similarity.hybrid_similarity` | دالة |
| `بوك_طابق_ماتشينج_سيميلاريتي_ويغتيد_راتيو` | `book_match.matching.similarity.weighted_ratio` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_ستريب_سوبتيتل` | `book_match.matching.normalizers.strip_subtitle` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_ستريب_سيريس_ماركيرس` | `book_match.matching.normalizers.strip_series_markers` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_اوثور` | `book_match.matching.normalizers.normalize_author` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_اوثور_قائمة` | `book_match.matching.normalizers.normalize_author_list` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_اوثورس` | `book_match.matching.normalizers.normalize_authors` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_بوبليشير` | `book_match.matching.normalizers.normalize_publisher` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_تيتل` | `book_match.matching.normalizers.normalize_title` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_لانجواج` | `book_match.matching.normalizers.normalize_language` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_نورماليز_نص` | `book_match.matching.normalizers.normalize_text` | دالة |
| `بوك_طابق_ماتشينج_نورماليزيرس_يكستراكت_سيريس_معلومات` | `book_match.matching.normalizers.extract_series_info` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_جينيرات_شورت_يكسبلاناتيون` | `book_match.matching.explainer.generate_short_explanation` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_جينيرات_يكسبلاناتيون` | `book_match.matching.explainer.generate_explanation` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_اوثور_عامل` | `book_match.matching.explainer.explain_author_factor` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_بوبليشير_عامل` | `book_match.matching.explainer.explain_publisher_factor` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_تيتل_عامل` | `book_match.matching.explainer.explain_title_factor` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_سنة_عامل` | `book_match.matching.explainer.explain_year_factor` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_عامل` | `book_match.matching.explainer.explain_factor` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_لانجواج_عامل` | `book_match.matching.explainer.explain_language_factor` | دالة |
| `بوك_طابق_ماتشينج_يكسبلينير_يكسبلين_يسبن_عامل` | `book_match.matching.explainer.explain_isbn_factor` | دالة |
| `بوك_طابق_ماتشينج_ينجين_بوك_ماتشير` | `book_match.matching.engine.BookMatcher` | دالة |
| `بوك_طابق_ماتشينج_ينجين_بوك_ماتشير_طابق` | `book_match.matching.engine.BookMatcher.match` | دالة |
| `بوك_طابق_ماتشينج_ينجين_بوك_ماتشير_طابق_كثير` | `book_match.matching.engine.BookMatcher.match_many` | دالة |
| `بوك_طابق_ماتشينج_ينجين_بوك_ماتشير_كويك_سكور` | `book_match.matching.engine.BookMatcher.quick_score` | دالة |
| `بوك_طابق_يسبن_فاليدات_فاليدات_يسبن` | `book_match.isbn.validate.validate_isbn` | دالة |
| `بوك_طابق_يسبن_فاليدات_كالكولات_يسبن_10_تشيكسوم` | `book_match.isbn.validate.calculate_isbn10_checksum` | دالة |
| `بوك_طابق_يسبن_فاليدات_كالكولات_يسبن_13_تشيكسوم` | `book_match.isbn.validate.calculate_isbn13_checksum` | دالة |
| `بوك_طابق_يسبن_فاليدات_هل_فاليد_يسبن` | `book_match.isbn.validate.is_valid_isbn` | دالة |
| `بوك_طابق_يسبن_فاليدات_هل_فاليد_يسبن_10` | `book_match.isbn.validate.is_valid_isbn10` | دالة |
| `بوك_طابق_يسبن_فاليدات_هل_فاليد_يسبن_13` | `book_match.isbn.validate.is_valid_isbn13` | دالة |
| `بوك_طابق_يسبن_كومبار_كومبار_يسبنس` | `book_match.isbn.compare.compare_isbns` | دالة |
| `بوك_طابق_يسبن_كومبار_يسبن_طابق_سكور` | `book_match.isbn.compare.isbn_match_score` | دالة |
| `بوك_طابق_يسبن_كونفيرت_نورماليز_إلى_يسبن_13` | `book_match.isbn.convert.normalize_to_isbn13` | دالة |
| `بوك_طابق_يسبن_كونفيرت_يسبن_10_إلى_يسبن_13` | `book_match.isbn.convert.isbn10_to_isbn13` | دالة |
| `بوك_طابق_يسبن_كونفيرت_يسبن_13_إلى_يسبن_10` | `book_match.isbn.convert.isbn13_to_isbn10` | دالة |
| `بوك_طابق_يسبن_نورماليز_فورمات_يسبن` | `book_match.isbn.normalize.format_isbn` | دالة |
| `بوك_طابق_يسبن_نورماليز_نورماليز_يسبن` | `book_match.isbn.normalize.normalize_isbn` | دالة |
| `بوك_طابق_يسبن_نورماليز_يكستراكت_يسبنس` | `book_match.isbn.normalize.extract_isbns` | دالة |
| `بوك_طابق_باتش_بروسيسور_TYPE_تشيكينج` | `book_match.batch.processor.TYPE_CHECKING` | ثابت |
| `بوك_طابق_باتش_بلوكينج_TYPE_تشيكينج` | `book_match.batch.blocking.TYPE_CHECKING` | ثابت |
| `بوك_طابق_ساورسيس_أساس_TYPE_تشيكينج` | `book_match.sources.base.TYPE_CHECKING` | ثابت |
| `بوك_طابق_ساورسيس_جوجل_بوكس_جوجل_بوكس_ساورك_BASE_URL` | `book_match.sources.google_books.GoogleBooksSource.BASE_URL` | ثابت |
| `بوك_طابق_ساورسيس_ريسولفير_TYPE_تشيكينج` | `book_match.sources.resolver.TYPE_CHECKING` | ثابت |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_BASE_URL` | `book_match.sources.openlibrary.OpenLibrarySource.BASE_URL` | ثابت |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_ISBN_URL` | `book_match.sources.openlibrary.OpenLibrarySource.ISBN_URL` | ثابت |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_WORKS_URL` | `book_match.sources.openlibrary.OpenLibrarySource.WORKS_URL` | ثابت |
| `بوك_طابق_ساورسيس_وبينليبراري_افتح_ليبراري_ساورك_سيرتش_URL` | `book_match.sources.openlibrary.OpenLibrarySource.SEARCH_URL` | ثابت |
| `بوك_طابق_ماتشينج_ينجين_MAX_اوثورس` | `book_match.matching.engine.MAX_AUTHORS` | ثابت |
| `بوك_طابق_ماتشينج_ينجين_TYPE_تشيكينج` | `book_match.matching.engine.TYPE_CHECKING` | ثابت |
