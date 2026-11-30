package com.yourname.englishbangladictionary.data.user

import kotlinx.coroutines.flow.Flow

class UserRepository(
    private val dao: UserDao,
) {
    fun observeRecentHistory(limit: Int = 8): Flow<List<HistoryEntity>> =
        dao.observeRecentHistory(limit)

    fun observeAllHistory(): Flow<List<HistoryEntity>> = dao.observeHistory()

    fun observeBookmarks(): Flow<List<BookmarkEntity>> = dao.observeBookmarks()

    fun observeIsBookmarked(entryKey: String): Flow<Boolean> = dao.observeIsBookmarked(entryKey)

    suspend fun recordHistoryView(entryKey: String, nowMs: Long = System.currentTimeMillis()) {
        dao.recordViewAndPrune(entryKey = entryKey, timestampMs = nowMs, maxRows = 500)
    }

    suspend fun setBookmarked(entryKey: String, bookmarked: Boolean, nowMs: Long = System.currentTimeMillis()) {
        if (bookmarked) {
            dao.insertBookmark(BookmarkEntity(entryKey = entryKey, createdAt = nowMs))
        } else {
            dao.deleteBookmark(entryKey)
        }
    }

    suspend fun deleteHistoryItem(entryKey: String) = dao.deleteHistoryItem(entryKey)

    suspend fun clearHistory() = dao.clearHistory()

    suspend fun clearBookmarks() = dao.clearBookmarks()
}
