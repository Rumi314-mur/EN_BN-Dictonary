package com.yourname.englishbangladictionary.data.dictionary

enum class Accent {
    US,
    UK,
}

data class WordExample(
    val id: Int,
    val en: String,
    val bn: String,
    val source: String,
)

data class WordSense(
    val id: Int,
    val pos: String,
    val senseNo: Int,
    val bnMeaning: String,
    val bnAlt: String?,
    val enDefinition: String,
    val registerLabel: String?,
    val source: String,
    val isReviewed: Boolean,
    val examples: List<WordExample>,
)

data class WordRelation(
    val id: Int,
    val text: String,
    val targetEntryKey: String?,
    val type: String, // "syn" or "ant"
    val rank: Int,
)

data class WordForm(
    val formNorm: String,
    val formType: String,
)

data class WordDetail(
    val entryId: Int,
    val entryKey: String,
    val headword: String,
    val freqRank: Int,
    val ipaUs: String?,
    val ipaUk: String?,
    val bnPhonetic: String?,
    val audioUsPart: Int,
    val audioUsOff: Long,
    val audioUsLen: Long,
    val audioUkPart: Int,
    val audioUkOff: Long,
    val audioUkLen: Long,
    val sensesByPos: Map<String, List<WordSense>>,
    val synonyms: List<WordRelation>,
    val antonyms: List<WordRelation>,
    val forms: List<WordForm>,
    val sources: List<String>,
    val hasUnreviewedBangla: Boolean,
)
