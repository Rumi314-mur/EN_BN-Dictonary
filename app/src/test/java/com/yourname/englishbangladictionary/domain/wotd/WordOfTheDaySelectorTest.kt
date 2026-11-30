package com.yourname.englishbangladictionary.domain.wotd

import com.yourname.englishbangladictionary.domain.search.IndexedHeadword
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Test

class WordOfTheDaySelectorTest {
    private val pool = (1..50).map { i ->
        IndexedHeadword(
            entryId = i,
            entryKey = "word$i",
            headword = "word$i",
            headwordNorm = "word$i",
            freqRank = 1500 + i * 20,
            primaryPos = "noun",
            primaryBn = "শব্দ$i",
        )
    }

    @Test
    fun selectionIsDeterministicForSameDate() {
        val first = WordOfTheDaySelector.selectForDate(pool, "2026-12-01")
        val second = WordOfTheDaySelector.selectForDate(pool, "2026-12-01")
        assertNotNull(first)
        assertEquals(first, second)
    }

    @Test
    fun emptyPoolReturnsNull() {
        assertNull(WordOfTheDaySelector.selectForDate(emptyList(), "2026-12-01"))
    }
}
