package com.yourname.englishbangladictionary.domain.wotd

import com.yourname.englishbangladictionary.domain.search.IndexedHeadword
import java.security.MessageDigest
import java.util.Calendar
import java.util.Locale

object WordOfTheDaySelector {
    fun todayDateKey(calendar: Calendar = Calendar.getInstance()): String {
        val year = calendar.get(Calendar.YEAR)
        val month = calendar.get(Calendar.MONTH) + 1
        val day = calendar.get(Calendar.DAY_OF_MONTH)
        return String.format(Locale.US, "%04d-%02d-%02d", year, month, day)
    }

    fun selectForDate(pool: List<IndexedHeadword>, dateKey: String): IndexedHeadword? {
        if (pool.isEmpty()) return null
        val digest = MessageDigest.getInstance("SHA-256").digest(dateKey.toByteArray(Charsets.UTF_8))
        val unsignedInt = ((digest[0].toInt() and 0x7F) shl 24) or
            ((digest[1].toInt() and 0xFF) shl 16) or
            ((digest[2].toInt() and 0xFF) shl 8) or
            (digest[3].toInt() and 0xFF)
        val index = unsignedInt % pool.size
        return pool[index]
    }
}
