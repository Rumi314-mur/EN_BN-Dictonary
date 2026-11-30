package com.yourname.englishbangladictionary.domain.search

import java.text.Normalizer
import java.util.Locale

object TextNormalizer {
    private val apostropheRegex = Regex("[\u2018\u2019\u201B\u02BC\u0060\u00B4]")
    private val hyphenRegex = Regex("[\u2010\u2011\u2012\u2013\u2014\u2212]")
    private val combiningMarksRegex = Regex("\\p{InCombiningDiacriticalMarks}+")
    private val whitespaceRegex = Regex("\\s+")

    fun normalize(input: String): String {
        if (input.isBlank()) return ""
        val unified = input
            .replace(apostropheRegex, "'")
            .replace(hyphenRegex, "-")
        val decomposed = Normalizer.normalize(unified, Normalizer.Form.NFKD)
        val stripped = combiningMarksRegex.replace(decomposed, "")
        return stripped
            .lowercase(Locale.ROOT)
            .trim()
            .replace(whitespaceRegex, " ")
    }

    fun containsBengali(input: String): Boolean =
        input.any { ch -> ch in '\u0980'..'\u09FF' }
}
