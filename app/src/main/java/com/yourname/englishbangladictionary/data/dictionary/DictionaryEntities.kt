package com.yourname.englishbangladictionary.data.dictionary

import androidx.room.ColumnInfo
import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey

@Entity(tableName = "meta")
data class MetaEntity(
    @PrimaryKey
    @ColumnInfo(name = "key")
    val key: String,
    @ColumnInfo(name = "value")
    val value: String,
)

@Entity(
    tableName = "entries",
    indices = [
        Index(value = ["entry_key"], unique = true, name = "index_entries_entry_key"),
        Index(value = ["headword_norm"], name = "index_entries_headword_norm"),
        Index(value = ["freq_rank"], name = "index_entries_freq_rank"),
    ],
)
data class EntryEntity(
    @PrimaryKey
    @ColumnInfo(name = "id")
    val id: Int,
    @ColumnInfo(name = "entry_key")
    val entryKey: String,
    @ColumnInfo(name = "headword")
    val headword: String,
    @ColumnInfo(name = "headword_norm")
    val headwordNorm: String,
    @ColumnInfo(name = "freq_rank")
    val freqRank: Int,
    @ColumnInfo(name = "ipa_us")
    val ipaUs: String?,
    @ColumnInfo(name = "ipa_uk")
    val ipaUk: String?,
    @ColumnInfo(name = "bn_phonetic")
    val bnPhonetic: String?,
    @ColumnInfo(name = "audio_us_part", defaultValue = "0")
    val audioUsPart: Int = 0,
    @ColumnInfo(name = "audio_us_off", defaultValue = "0")
    val audioUsOff: Long = 0L,
    @ColumnInfo(name = "audio_us_len", defaultValue = "0")
    val audioUsLen: Long = 0L,
    @ColumnInfo(name = "audio_uk_part", defaultValue = "0")
    val audioUkPart: Int = 0,
    @ColumnInfo(name = "audio_uk_off", defaultValue = "0")
    val audioUkOff: Long = 0L,
    @ColumnInfo(name = "audio_uk_len", defaultValue = "0")
    val audioUkLen: Long = 0L,
)

@Entity(
    tableName = "senses",
    foreignKeys = [
        ForeignKey(
            entity = EntryEntity::class,
            parentColumns = ["id"],
            childColumns = ["entry_id"],
            onDelete = ForeignKey.CASCADE,
        ),
    ],
    indices = [
        Index(value = ["entry_id"], name = "index_senses_entry_id"),
    ],
)
data class SenseEntity(
    @PrimaryKey
    @ColumnInfo(name = "id")
    val id: Int,
    @ColumnInfo(name = "entry_id")
    val entryId: Int,
    @ColumnInfo(name = "pos")
    val pos: String,
    @ColumnInfo(name = "sense_no")
    val senseNo: Int,
    @ColumnInfo(name = "bn_meaning")
    val bnMeaning: String,
    @ColumnInfo(name = "bn_alt")
    val bnAlt: String?,
    @ColumnInfo(name = "en_definition")
    val enDefinition: String,
    @ColumnInfo(name = "register_label")
    val registerLabel: String?,
    @ColumnInfo(name = "source")
    val source: String,
    @ColumnInfo(name = "review_status", defaultValue = "0")
    val reviewStatus: Int = 0,
)

@Entity(
    tableName = "examples",
    foreignKeys = [
        ForeignKey(
            entity = SenseEntity::class,
            parentColumns = ["id"],
            childColumns = ["sense_id"],
            onDelete = ForeignKey.CASCADE,
        ),
    ],
    indices = [
        Index(value = ["sense_id"], name = "index_examples_sense_id"),
    ],
)
data class ExampleEntity(
    @PrimaryKey
    @ColumnInfo(name = "id")
    val id: Int,
    @ColumnInfo(name = "sense_id")
    val senseId: Int,
    @ColumnInfo(name = "en")
    val en: String,
    @ColumnInfo(name = "bn")
    val bn: String,
    @ColumnInfo(name = "source")
    val source: String,
)

@Entity(
    tableName = "relations",
    foreignKeys = [
        ForeignKey(
            entity = EntryEntity::class,
            parentColumns = ["id"],
            childColumns = ["entry_id"],
            onDelete = ForeignKey.CASCADE,
        ),
        ForeignKey(
            entity = EntryEntity::class,
            parentColumns = ["id"],
            childColumns = ["related_entry_id"],
            onDelete = ForeignKey.SET_NULL,
        ),
    ],
    indices = [
        Index(value = ["entry_id"], name = "index_relations_entry_id"),
        Index(value = ["related_entry_id"], name = "index_relations_related_entry_id"),
    ],
)
data class RelationEntity(
    @PrimaryKey(autoGenerate = true)
    @ColumnInfo(name = "id")
    val id: Int = 0,
    @ColumnInfo(name = "entry_id")
    val entryId: Int,
    @ColumnInfo(name = "related_text")
    val relatedText: String,
    @ColumnInfo(name = "related_entry_id")
    val relatedEntryId: Int?,
    @ColumnInfo(name = "type")
    val type: String,
    @ColumnInfo(name = "rank")
    val rank: Int,
)

@Entity(
    tableName = "forms",
    primaryKeys = ["form_norm", "entry_id", "form_type"],
    foreignKeys = [
        ForeignKey(
            entity = EntryEntity::class,
            parentColumns = ["id"],
            childColumns = ["entry_id"],
            onDelete = ForeignKey.CASCADE,
        ),
    ],
    indices = [
        Index(value = ["form_norm"], name = "index_forms_form_norm"),
        Index(value = ["entry_id"], name = "index_forms_entry_id"),
    ],
)
data class FormEntity(
    @ColumnInfo(name = "form_norm")
    val formNorm: String,
    @ColumnInfo(name = "entry_id")
    val entryId: Int,
    @ColumnInfo(name = "form_type")
    val formType: String,
)

data class SearchIndexRow(
    @ColumnInfo(name = "id")
    val id: Int,
    @ColumnInfo(name = "entry_key")
    val entryKey: String,
    @ColumnInfo(name = "headword")
    val headword: String,
    @ColumnInfo(name = "headword_norm")
    val headwordNorm: String,
    @ColumnInfo(name = "freq_rank")
    val freqRank: Int,
    @ColumnInfo(name = "primary_pos")
    val primaryPos: String,
    @ColumnInfo(name = "primary_bn")
    val primaryBn: String,
)
