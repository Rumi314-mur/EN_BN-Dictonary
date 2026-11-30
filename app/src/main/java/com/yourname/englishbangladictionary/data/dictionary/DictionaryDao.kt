package com.yourname.englishbangladictionary.data.dictionary

import androidx.room.Dao
import androidx.room.Query

@Dao
interface DictionaryDao {
    @Query("SELECT * FROM meta")
    suspend fun getAllMeta(): List<MetaEntity>

    @Query(
        """
        SELECT e.id, e.entry_key, e.headword, e.headword_norm, e.freq_rank,
               COALESCE(
                   (SELECT s.pos FROM senses s WHERE s.entry_id = e.id ORDER BY s.id ASC LIMIT 1),
                   ''
               ) AS primary_pos,
               COALESCE(
                   (SELECT s.bn_meaning FROM senses s WHERE s.entry_id = e.id ORDER BY s.id ASC LIMIT 1),
                   ''
               ) AS primary_bn
        FROM entries e
        ORDER BY e.freq_rank ASC, e.id ASC
        """,
    )
    suspend fun getAllSearchIndexRows(): List<SearchIndexRow>

    @Query("SELECT * FROM forms")
    suspend fun getAllForms(): List<FormEntity>

    @Query("SELECT * FROM entries WHERE entry_key = :entryKey LIMIT 1")
    suspend fun getEntryByKey(entryKey: String): EntryEntity?

    @Query("SELECT * FROM entries WHERE id = :entryId LIMIT 1")
    suspend fun getEntryById(entryId: Int): EntryEntity?

    @Query("SELECT * FROM senses WHERE entry_id = :entryId ORDER BY pos ASC, sense_no ASC, id ASC")
    suspend fun getSensesForEntry(entryId: Int): List<SenseEntity>

    @Query(
        """
        SELECT ex.* FROM examples ex
        JOIN senses s ON s.id = ex.sense_id
        WHERE s.entry_id = :entryId
        ORDER BY ex.id ASC
        """,
    )
    suspend fun getExamplesForEntry(entryId: Int): List<ExampleEntity>

    @Query("SELECT * FROM relations WHERE entry_id = :entryId ORDER BY type ASC, rank ASC")
    suspend fun getRelationsForEntry(entryId: Int): List<RelationEntity>

    @Query("SELECT * FROM forms WHERE entry_id = :entryId ORDER BY form_type ASC, form_norm ASC")
    suspend fun getFormsForEntry(entryId: Int): List<FormEntity>

    @Query(
        """
        SELECT DISTINCT e.id, e.entry_key, e.headword, e.headword_norm, e.freq_rank,
               COALESCE(
                   (SELECT s.pos FROM senses s WHERE s.entry_id = e.id ORDER BY s.id ASC LIMIT 1),
                   ''
               ) AS primary_pos,
               COALESCE(
                   (SELECT s.bn_meaning FROM senses s WHERE s.entry_id = e.id ORDER BY s.id ASC LIMIT 1),
                   ''
               ) AS primary_bn
        FROM entries e
        JOIN senses s ON s.entry_id = e.id
        JOIN examples ex ON ex.sense_id = s.id
        WHERE e.freq_rank BETWEEN 1500 AND 5000
        ORDER BY e.entry_key ASC
        """,
    )
    suspend fun getWordOfTheDayPool(): List<SearchIndexRow>
}
