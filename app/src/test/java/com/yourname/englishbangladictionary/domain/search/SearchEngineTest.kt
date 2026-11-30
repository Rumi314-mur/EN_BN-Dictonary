package com.yourname.englishbangladictionary.domain.search

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test

class SearchEngineTest {
    private lateinit var snapshot: SearchIndexSnapshot
    private val engine = SearchEngine()

    @Before
    fun setup() {
        val headwords = listOf(
            IndexedHeadword(1, "run", "run", "run", 45, "verb", "দৌড়ানো"),
            IndexedHeadword(2, "receive", "receive", "receive", 320, "verb", "গ্রহণ করা"),
            IndexedHeadword(3, "bet", "bet", "bet", 980, "verb", "বাজি ধরা"),
            IndexedHeadword(4, "better", "better", "better", 120, "adjective", "আরও ভালো"),
            IndexedHeadword(5, "good", "good", "good", 35, "adjective", "ভালো"),
            IndexedHeadword(6, "cafe", "café", "cafe", 1200, "noun", "ক্যাফে"),
        )
        val forms = listOf(
            IndexedForm("ran", 1, "past tense"),
            IndexedForm("running", 1, "present participle"),
            IndexedForm("runs", 1, "3rd person singular"),
            IndexedForm("received", 2, "past tense"),
            IndexedForm("betting", 3, "present participle"),
            IndexedForm("better", 5, "comparative"),
        )
        snapshot = SearchIndexSnapshot.build(headwords, forms)
    }

    @Test
    fun normalizerHandlesDiacriticsSpacesPunctuation() {
        assertEquals("cafe", TextNormalizer.normalize("  Café  "))
        assertEquals("don't-stop", TextNormalizer.normalize("Don’t—Stop"))
        assertEquals("run fast", TextNormalizer.normalize("  RUN   fast "))
    }

    @Test
    fun typoRuningMatchesRunViaRunningForm() {
        val response = engine.search("runing", snapshot)
        assertTrue(response.isDidYouMeanOnly)
        assertTrue(response.results.any { it.entryKey == "run" })
    }

    @Test
    fun typoRecieveMatchesReceive() {
        val response = engine.search("recieve", snapshot)
        assertTrue(response.isDidYouMeanOnly)
        assertEquals("receive", response.results.first().entryKey)
    }

    @Test
    fun inflectedFormRanMatchesRunWithFormNote() {
        val response = engine.search("ran", snapshot)
        assertFalse(response.isDidYouMeanOnly)
        val first = response.results.first()
        assertEquals("run", first.entryKey)
        assertEquals(SearchMatchKind.FORM, first.matchKind)
        assertEquals("ran", first.matchedForm)
    }

    @Test
    fun prefixBettMatchesBetterAndFuzzyBet() {
        val response = engine.search("bett", snapshot)
        val keys = response.results.map { it.entryKey }
        assertEquals("better", keys.first())
        assertTrue(keys.contains("bet"))
    }

    @Test
    fun emptyAndVeryLongInputsReturnEmptyWithoutCrashing() {
        assertTrue(engine.search("", snapshot).results.isEmpty())
        assertTrue(engine.search("   ", snapshot).results.isEmpty())
        val longQuery = "a".repeat(200)
        assertTrue(engine.search(longQuery, snapshot).results.isEmpty())
    }

    @Test
    fun bengaliInputSetsBengaliFlag() {
        val response = engine.search("দৌড়ানো", snapshot)
        assertTrue(response.isBengaliInput)
        assertTrue(response.results.isEmpty())
    }
}
