package com.yourname.englishbangladictionary.domain.search

import kotlin.math.abs

/**
 * Pure, fast in-memory search engine implementing Section 5 ranking:
 * 1. Exact headword match
 * 2. Exact match through the forms table (e.g. "ran" -> form of "run")
 * 3. Prefix matches ordered by freq_rank
 * 4. Fuzzy matches (Damerau-Levenshtein <= 1 for len <= 5, <= 2 for len > 5, length delta <= 2)
 * 5. "Did you mean..." mode when tiers 1-3 return nothing
 */
class SearchEngine {
    companion object {
        const val MAX_RESULTS = 20
        private const val MAX_QUERY_LEN = 64
    }

    fun search(rawQuery: String, snapshot: SearchIndexSnapshot): SearchResponse {
        if (rawQuery.isBlank()) {
            return SearchResponse(query = rawQuery, results = emptyList())
        }
        if (TextNormalizer.containsBengali(rawQuery)) {
            return SearchResponse(query = rawQuery, results = emptyList(), isBengaliInput = true)
        }

        val normalized = TextNormalizer.normalize(rawQuery)
        if (normalized.isEmpty() || normalized.length > MAX_QUERY_LEN) {
            return SearchResponse(query = rawQuery, results = emptyList())
        }

        val results = ArrayList<SearchResultItem>(MAX_RESULTS)
        val seenKeys = HashSet<String>(MAX_RESULTS * 2)

        fun addResult(
            hw: IndexedHeadword,
            kind: SearchMatchKind,
            matchedForm: String? = null,
            formType: String? = null,
        ): Boolean {
            if (results.size >= MAX_RESULTS) return false
            if (!seenKeys.add(hw.entryKey)) return true
            results.add(
                SearchResultItem(
                    entryKey = hw.entryKey,
                    headword = hw.headword,
                    primaryPos = hw.primaryPos,
                    primaryBn = hw.primaryBn,
                    matchKind = kind,
                    matchedForm = matchedForm,
                    formType = formType,
                ),
            )
            return results.size < MAX_RESULTS
        }

        // Tier 1: Exact headword match
        snapshot.byNorm[normalized]?.forEach { hw ->
            if (!addResult(hw, SearchMatchKind.EXACT)) {
                return SearchResponse(query = rawQuery, results = results)
            }
        }

        // Tier 2: Exact match through forms table
        snapshot.formsByNorm[normalized]
            ?.sortedBy { snapshot.byId[it.entryId]?.freqRank ?: Int.MAX_VALUE }
            ?.forEach { form ->
                val hw = snapshot.byId[form.entryId] ?: return@forEach
                if (!addResult(hw, SearchMatchKind.FORM, matchedForm = form.formNorm, formType = form.formType)) {
                    return SearchResponse(query = rawQuery, results = results)
                }
            }

        // Tier 3: Prefix matches ordered by freq_rank (headwords are pre-sorted by freq_rank)
        for (hw in snapshot.headwords) {
            if (hw.headwordNorm.startsWith(normalized) && hw.headwordNorm != normalized) {
                if (!addResult(hw, SearchMatchKind.PREFIX)) {
                    return SearchResponse(query = rawQuery, results = results)
                }
            }
        }

        val primaryMatchCount = results.size

        // Tier 4: Fuzzy matches if we still have room (and query has at least 2 chars)
        if (results.size < MAX_RESULTS && normalized.length >= 2) {
            val maxDist = if (normalized.length <= 5) 1 else 2
            data class FuzzyCandidate(
                val hw: IndexedHeadword,
                val distance: Int,
                val matchedForm: String?,
                val formType: String?,
            )

            val bestByKey = HashMap<String, FuzzyCandidate>()

            for (hw in snapshot.headwords) {
                if (seenKeys.contains(hw.entryKey)) continue
                if (abs(hw.headwordNorm.length - normalized.length) > 2) continue
                val dist = DamerauLevenshtein.distanceWithin(normalized, hw.headwordNorm, maxDist) ?: continue
                val existing = bestByKey[hw.entryKey]
                if (existing == null || dist < existing.distance) {
                    bestByKey[hw.entryKey] = FuzzyCandidate(hw, dist, null, null)
                }
            }

            // Also check inflected forms (e.g., "runing" -> form "running" of "run")
            for (form in snapshot.allForms) {
                val hw = snapshot.byId[form.entryId] ?: continue
                if (seenKeys.contains(hw.entryKey)) continue
                if (abs(form.formNorm.length - normalized.length) > 2) continue
                val dist = DamerauLevenshtein.distanceWithin(normalized, form.formNorm, maxDist) ?: continue
                val existing = bestByKey[hw.entryKey]
                if (existing == null || dist < existing.distance) {
                    bestByKey[hw.entryKey] = FuzzyCandidate(hw, dist, form.formNorm, form.formType)
                }
            }

            val sortedFuzzy = bestByKey.values.sortedWith(
                compareBy<FuzzyCandidate> { it.distance }
                    .thenBy { it.hw.freqRank }
                    .thenBy { it.hw.headwordNorm },
            )
            for (cand in sortedFuzzy) {
                if (!addResult(cand.hw, SearchMatchKind.FUZZY, cand.matchedForm, cand.formType)) break
            }
        }

        val isDidYouMeanOnly = primaryMatchCount == 0 && results.isNotEmpty()
        return SearchResponse(
            query = rawQuery,
            results = results,
            isBengaliInput = false,
            isDidYouMeanOnly = isDidYouMeanOnly,
        )
    }
}
