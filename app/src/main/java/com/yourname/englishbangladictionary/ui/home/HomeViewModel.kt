package com.yourname.englishbangladictionary.ui.home

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import com.yourname.englishbangladictionary.data.dictionary.DictionaryRepository
import com.yourname.englishbangladictionary.data.user.UserRepository
import com.yourname.englishbangladictionary.domain.search.InMemorySearchIndex
import com.yourname.englishbangladictionary.domain.search.IndexedHeadword
import com.yourname.englishbangladictionary.domain.wotd.WordOfTheDaySelector
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class HomeUiState(
    val isIndexReady: Boolean = false,
    val wordOfTheDay: IndexedHeadword? = null,
    val recentWords: List<IndexedHeadword> = emptyList(),
)

class HomeViewModel(
    private val dictionaryRepository: DictionaryRepository,
    private val userRepository: UserRepository,
    private val searchIndex: InMemorySearchIndex,
) : ViewModel() {

    private val wordOfTheDay = MutableStateFlow<IndexedHeadword?>(null)

    val uiState: StateFlow<HomeUiState> = combine(
        searchIndex.snapshot,
        wordOfTheDay,
        userRepository.observeRecentHistory(limit = 8),
    ) { snapshot, wotd, recentEntities ->
        val recentWords = if (snapshot == null) {
            emptyList()
        } else {
            recentEntities.mapNotNull { snapshot.byKey[it.entryKey] }
        }
        HomeUiState(
            isIndexReady = snapshot != null,
            wordOfTheDay = wotd,
            recentWords = recentWords,
        )
    }.stateIn(
        scope = viewModelScope,
        started = SharingStarted.WhileSubscribed(5_000),
        initialValue = HomeUiState(),
    )

    init {
        viewModelScope.launch(Dispatchers.IO) {
            searchIndex.ensureLoaded()
            val pool = dictionaryRepository.getWordOfTheDayPool()
            val today = WordOfTheDaySelector.todayDateKey()
            wordOfTheDay.value = WordOfTheDaySelector.selectForDate(pool, today)
        }
    }

    companion object {
        fun factory(
            dictionaryRepository: DictionaryRepository,
            userRepository: UserRepository,
            searchIndex: InMemorySearchIndex,
        ): ViewModelProvider.Factory = object : ViewModelProvider.Factory {
            @Suppress("UNCHECKED_CAST")
            override fun <T : ViewModel> create(modelClass: Class<T>): T =
                HomeViewModel(dictionaryRepository, userRepository, searchIndex) as T
        }
    }
}
