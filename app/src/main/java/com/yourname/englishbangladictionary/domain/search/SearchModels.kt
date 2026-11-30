package com.yourname.englishbangladictionary.domain.search

data class IndexedHeadword(
    val entryId: Int,
    val entryKey: String,
    val headword: String,
    val headwordNorm: String,
    val freqRank: Int,
    val primaryPos: String,
    val primaryBn: String,
)

data class IndexedForm(
    val formNorm: String,
    val entryId: Int,
    val formType: String,
)

enum class SearchMatchKind {
    EXACT,
    FORM,
    PREFIX,
    FUZZY,
}

data class SearchResultItem(
    val entryKey: String,
    val headword: String,
    val primaryPos: String,
    val primaryBn: String,
    val matchKind: SearchMatchKind,
    val matchedForm: String? = null,
    val formType: String? = null,
)

data class SearchResponse(
    val query: String,
    val results: List<SearchResultItem>,
    val isBengaliInput: Boolean = false,
    val isDidYouMeanOnly: Boolean = false,
)
