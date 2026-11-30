package com.yourname.englishbangladictionary.data.dictionary

import com.yourname.englishbangladictionary.domain.search.IndexedForm
import com.yourname.englishbangladictionary.domain.search.IndexedHeadword

class DictionaryRepository(
    private val dao: DictionaryDao,
) {
    suspend fun loadIndexData(): Pair<List<IndexedHeadword>, List<IndexedForm>> {
        val rows = dao.getAllSearchIndexRows()
        val forms = dao.getAllForms()
        val headwords = rows.map { row ->
            IndexedHeadword(
                entryId = row.id,
                entryKey = row.entryKey,
                headword = row.headword,
                headwordNorm = row.headwordNorm,
                freqRank = row.freqRank,
                primaryPos = row.primaryPos,
                primaryBn = row.primaryBn,
            )
        }
        val indexedForms = forms.map { form ->
            IndexedForm(
                formNorm = form.formNorm,
                entryId = form.entryId,
                formType = form.formType,
            )
        }
        return headwords to indexedForms
    }

    suspend fun getWordOfTheDayPool(): List<IndexedHeadword> =
        dao.getWordOfTheDayPool().map { row ->
            IndexedHeadword(
                entryId = row.id,
                entryKey = row.entryKey,
                headword = row.headword,
                headwordNorm = row.headwordNorm,
                freqRank = row.freqRank,
                primaryPos = row.primaryPos,
                primaryBn = row.primaryBn,
            )
        }

    suspend fun getWordDetail(entryKey: String): WordDetail? {
        val entry = dao.getEntryByKey(entryKey) ?: return null
        val senseEntities = dao.getSensesForEntry(entry.id)
        val exampleEntities = dao.getExamplesForEntry(entry.id)
        val relationEntities = dao.getRelationsForEntry(entry.id)
        val formEntities = dao.getFormsForEntry(entry.id)

        val examplesBySense = exampleEntities.groupBy { it.senseId }
        val senses = senseEntities.map { s ->
            WordSense(
                id = s.id,
                pos = s.pos,
                senseNo = s.senseNo,
                bnMeaning = s.bnMeaning,
                bnAlt = s.bnAlt,
                enDefinition = s.enDefinition,
                registerLabel = s.registerLabel,
                source = s.source,
                isReviewed = s.reviewStatus == 1,
                examples = (examplesBySense[s.id] ?: emptyList()).map { ex ->
                    WordExample(id = ex.id, en = ex.en, bn = ex.bn, source = ex.source)
                },
            )
        }

        // Preserve first-seen POS order while grouping senses cleanly
        val sensesByPos = linkedMapOf<String, MutableList<WordSense>>()
        for (sense in senses) {
            sensesByPos.getOrPut(sense.pos) { mutableListOf() }.add(sense)
        }

        val relations = relationEntities.map { rel ->
            val targetKey = rel.relatedEntryId?.let { id -> dao.getEntryById(id)?.entryKey }
            WordRelation(
                id = rel.id,
                text = rel.relatedText,
                targetEntryKey = targetKey,
                type = rel.type,
                rank = rel.rank,
            )
        }

        val synonyms = relations.filter { it.type == "syn" }.sortedBy { it.rank }
        val antonyms = relations.filter { it.type == "ant" }.sortedBy { it.rank }
        val forms = formEntities.map { WordForm(formNorm = it.formNorm, formType = it.formType) }

        val sources = buildSet {
            senses.forEach { if (it.source.isNotBlank()) add(it.source) }
            exampleEntities.forEach { if (it.source.isNotBlank()) add(it.source) }
        }.sorted()

        return WordDetail(
            entryId = entry.id,
            entryKey = entry.entryKey,
            headword = entry.headword,
            freqRank = entry.freqRank,
            ipaUs = entry.ipaUs,
            ipaUk = entry.ipaUk,
            bnPhonetic = entry.bnPhonetic,
            audioUsPart = entry.audioUsPart,
            audioUsOff = entry.audioUsOff,
            audioUsLen = entry.audioUsLen,
            audioUkPart = entry.audioUkPart,
            audioUkOff = entry.audioUkOff,
            audioUkLen = entry.audioUkLen,
            sensesByPos = sensesByPos,
            synonyms = synonyms,
            antonyms = antonyms,
            forms = forms,
            sources = sources,
            hasUnreviewedBangla = senses.any { !it.isReviewed },
        )
    }

    suspend fun getMetaMap(): Map<String, String> =
        dao.getAllMeta().associate { it.key to it.value }
}
