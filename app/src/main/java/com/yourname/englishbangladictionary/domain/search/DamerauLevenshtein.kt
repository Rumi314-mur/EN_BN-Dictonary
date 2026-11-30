package com.yourname.englishbangladictionary.domain.search

import kotlin.math.abs
import kotlin.math.min

/**
 * Optimal String Alignment (restricted Damerau-Levenshtein) distance with
 * early exit when the minimum possible distance exceeds [maxDistance].
 */
object DamerauLevenshtein {
    fun distanceWithin(a: String, b: String, maxDistance: Int): Int? {
        val lenA = a.length
        val lenB = b.length
        if (abs(lenA - lenB) > maxDistance) return null
        if (a == b) return 0
        if (lenA == 0) return if (lenB <= maxDistance) lenB else null
        if (lenB == 0) return if (lenA <= maxDistance) lenA else null

        var prevPrev = IntArray(lenB + 1)
        var prev = IntArray(lenB + 1) { it }
        var curr = IntArray(lenB + 1)

        for (i in 1..lenA) {
            curr[0] = i
            var rowMin = curr[0]
            val ca = a[i - 1]
            for (j in 1..lenB) {
                val cb = b[j - 1]
                val cost = if (ca == cb) 0 else 1
                var best = min(
                    min(prev[j] + 1, curr[j - 1] + 1),
                    prev[j - 1] + cost,
                )
                if (i > 1 && j > 1 && ca == b[j - 2] && a[i - 2] == cb) {
                    best = min(best, prevPrev[j - 2] + 1)
                }
                curr[j] = best
                if (best < rowMin) rowMin = best
            }
            if (rowMin > maxDistance) return null
            val tmp = prevPrev
            prevPrev = prev
            prev = curr
            curr = tmp
        }

        val result = prev[lenB]
        return if (result <= maxDistance) result else null
    }
}
