package com.yourname.englishbangladictionary.ui.detail

import com.yourname.englishbangladictionary.data.dictionary.Accent
import com.yourname.englishbangladictionary.data.dictionary.WordDetail
import com.yourname.englishbangladictionary.data.dictionary.WordExample
import com.yourname.englishbangladictionary.data.dictionary.WordRelation
import com.yourname.englishbangladictionary.data.dictionary.WordSense
import org.junit.Assert.assertTrue
import org.junit.Test

class WordCardFormatterTest {
    @Test
    fun formatsCleanPlainTextWordCard() {
        val detail = WordDetail(
            entryId = 1,
            entryKey = "run",
            headword = "run",
            freqRank = 45,
            ipaUs = "/rʌn/",
            ipaUk = "/rʌn/",
            bnPhonetic = "রান",
            audioUsPart = 0,
            audioUsOff = 0,
            audioUsLen = 0,
            audioUkPart = 0,
            audioUkOff = 0,
            audioUkLen = 0,
            sensesByPos = mapOf(
                "verb" to listOf(
                    WordSense(
                        id = 1,
                        pos = "verb",
                        senseNo = 1,
                        bnMeaning = "দৌড়ানো",
                        bnAlt = "ছুটে চলা",
                        enDefinition = "To move swiftly on foot.",
                        registerLabel = null,
                        source = "starter_curated",
                        isReviewed = false,
                        examples = listOf(
                            WordExample(1, "She runs every morning.", "তিনি প্রতিদিন সকালে দৌড়ান।", "original"),
                        ),
                    ),
                ),
            ),
            synonyms = listOf(WordRelation(1, "sprint", null, "syn", 1)),
            antonyms = listOf(WordRelation(2, "walk", "walk", "ant", 1)),
            forms = emptyList(),
            sources = listOf("starter_curated", "original"),
            hasUnreviewedBangla = true,
        )

        val text = WordCardFormatter.formatPlainText(detail, Accent.US)
        assertTrue(text.contains("run  /rʌn/ · রান"))
        assertTrue(text.contains("1. দৌড়ানো (ছুটে চলা)"))
        assertTrue(text.contains("She runs every morning."))
        assertTrue(text.contains("Synonyms: sprint"))
        assertTrue(text.contains("Antonyms: walk"))
    }
}
