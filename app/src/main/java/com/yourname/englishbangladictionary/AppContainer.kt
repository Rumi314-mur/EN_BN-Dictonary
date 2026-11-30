package com.yourname.englishbangladictionary

import android.content.Context
import com.yourname.englishbangladictionary.data.dictionary.DictionaryDatabase
import com.yourname.englishbangladictionary.data.dictionary.DictionaryRepository
import com.yourname.englishbangladictionary.data.user.UserDatabase
import com.yourname.englishbangladictionary.data.user.UserRepository
import com.yourname.englishbangladictionary.domain.search.InMemorySearchIndex
import com.yourname.englishbangladictionary.domain.search.SearchEngine
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch

class AppContainer(context: Context) {
    private val appContext = context.applicationContext
    val appScope = CoroutineScope(SupervisorJob() + Dispatchers.Default)

    private val dictionaryDatabase: DictionaryDatabase by lazy {
        DictionaryDatabase.create(appContext)
    }

    private val userDatabase: UserDatabase by lazy {
        UserDatabase.create(appContext)
    }

    val dictionaryRepository: DictionaryRepository by lazy {
        DictionaryRepository(dictionaryDatabase.dictionaryDao())
    }

    val userRepository: UserRepository by lazy {
        UserRepository(userDatabase.userDao())
    }

    val searchIndex: InMemorySearchIndex by lazy {
        InMemorySearchIndex(dictionaryRepository)
    }

    val searchEngine: SearchEngine = SearchEngine()

    fun warmUpIndexAsync() {
        appScope.launch(Dispatchers.IO) {
            searchIndex.ensureLoaded()
        }
    }
}
