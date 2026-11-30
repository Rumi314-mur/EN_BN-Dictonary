package com.yourname.englishbangladictionary.data.user

import androidx.room.ColumnInfo
import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "bookmarks")
data class BookmarkEntity(
    @PrimaryKey
    @ColumnInfo(name = "entry_key")
    val entryKey: String,
    @ColumnInfo(name = "created_at")
    val createdAt: Long,
)

@Entity(tableName = "history")
data class HistoryEntity(
    @PrimaryKey
    @ColumnInfo(name = "entry_key")
    val entryKey: String,
    @ColumnInfo(name = "last_viewed_at")
    val lastViewedAt: Long,
    @ColumnInfo(name = "view_count")
    val viewCount: Int,
)
