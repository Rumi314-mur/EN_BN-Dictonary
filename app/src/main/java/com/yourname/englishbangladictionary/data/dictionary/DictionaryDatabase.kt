package com.yourname.englishbangladictionary.data.dictionary

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase

@Database(
    entities = [
        MetaEntity::class,
        EntryEntity::class,
        SenseEntity::class,
        ExampleEntity::class,
        RelationEntity::class,
        FormEntity::class,
    ],
    version = 1,
    exportSchema = false,
)
abstract class DictionaryDatabase : RoomDatabase() {
    abstract fun dictionaryDao(): DictionaryDao

    companion object {
        private const val DB_NAME = "dictionary.db"

        fun create(context: Context): DictionaryDatabase =
            Room.databaseBuilder(
                context.applicationContext,
                DictionaryDatabase::class.java,
                DB_NAME,
            )
                .createFromAsset(DB_NAME)
                .fallbackToDestructiveMigration()
                .build()
    }
}
