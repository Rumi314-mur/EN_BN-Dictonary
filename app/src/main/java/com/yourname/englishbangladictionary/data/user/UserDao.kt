package com.yourname.englishbangladictionary.data.user

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Transaction
import kotlinx.coroutines.flow.Flow

@Dao
interface UserDao {
    @Query("SELECT * FROM bookmarks ORDER BY created_at DESC")
    fun observeBookmarks(): Flow<List<BookmarkEntity>>

    @Query("SELECT EXISTS(SELECT 1 FROM bookmarks WHERE entry_key = :entryKey)")
    fun observeIsBookmarked(entryKey: String): Flow<Boolean>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertBookmark(bookmark: BookmarkEntity)

    @Query("DELETE FROM bookmarks WHERE entry_key = :entryKey")
    suspend fun deleteBookmark(entryKey: String)

    @Query("DELETE FROM bookmarks")
    suspend fun clearBookmarks()

    @Query("SELECT * FROM history ORDER BY last_viewed_at DESC")
    fun observeHistory(): Flow<List<HistoryEntity>>

    @Query("SELECT * FROM history ORDER BY last_viewed_at DESC LIMIT :limit")
    fun observeRecentHistory(limit: Int): Flow<List<HistoryEntity>>

    @Query("SELECT * FROM history WHERE entry_key = :entryKey LIMIT 1")
    suspend fun getHistoryItem(entryKey: String): HistoryEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertHistoryItem(item: HistoryEntity)

    @Query(
        """
        DELETE FROM history
        WHERE entry_key NOT IN (
            SELECT entry_key FROM history ORDER BY last_viewed_at DESC LIMIT :maxRows
        )
        """,
    )
    suspend fun pruneHistory(maxRows: Int = 500)

    @Transaction
    suspend fun recordViewAndPrune(entryKey: String, timestampMs: Long, maxRows: Int = 500) {
        val existing = getHistoryItem(entryKey)
        val nextCount = (existing?.viewCount ?: 0) + 1
        upsertHistoryItem(
            HistoryEntity(
                entryKey = entryKey,
                lastViewedAt = timestampMs,
                viewCount = nextCount,
            ),
        )
        pruneHistory(maxRows)
    }

    @Query("DELETE FROM history WHERE entry_key = :entryKey")
    suspend fun deleteHistoryItem(entryKey: String)

    @Query("DELETE FROM history")
    suspend fun clearHistory()
}
