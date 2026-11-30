package com.yourname.englishbangladictionary.ui.detail

import com.yourname.englishbangladictionary.data.dictionary.Accent
import com.yourname.englishbangladictionary.data.dictionary.WordDetail

/**
 * Formats a clean, readable plain-text word card for Share / Copy (Section 6).
 */
object WordCardFormatter {
    fun formatPlainText(detail: WordDetail, accent: Accent): String {
        val sb = StringBuilder()
        sb.append(detail.headword)
        val ipa = when (accent) {
            Accent.US -> detail.ipaUs ?: detail.ipaUk
            Accent.UK -> detail.ipaUk ?: detail.ipaUs
        }
        val pronParts = buildList {
            if (!ipa.isNullOrBlank()) add(ipa)
            if (!detail.bnPhonetic.isNullOrBlank()) add(detail.bnPhonetic)
        }
        if (pronParts.isNotEmpty()) {
            sb.append("  ").append(pronParts.joinToString(" · "))
        }
        sb.append('\n')

        detail.sensesByPos.forEach { (pos, senses) ->
            sb.append('\n').append(pos).append('\n')
            senses.forEach { sense ->
                sb.append("${sense.senseNo}. ${sense.bnMeaning}")
                if (!sense.bnAlt.isNullOrBlank()) {
                    sb.append(" (${sense.bnAlt})")
                }
                sb.append('\n')
                sb.append("   ").append(sense.enDefinition).append('\n')
                val firstExample = sense.examples.firstOrNull()
                if (firstExample != null) {
                    sb.append("   \"${firstExample.en}\"\n")
                    sb.append("   ${firstExample.bn}\n")
                }
            }
        }

        if (detail.synonyms.isNotEmpty()) {
            sb.append("\nSynonyms: ")
                .append(detail.synonyms.joinToString(", ") { it.text })
                .append('\n')
        }
        if (detail.antonyms.isNotEmpty()) {
            sb.append("Antonyms: ")
                .append(detail.antonyms.joinToString(", ") { it.text })
                .append('\n')
        }

        sb.append("\n— English to Bangla Dictionary")
        return sb.toString().trim()
    }
}
