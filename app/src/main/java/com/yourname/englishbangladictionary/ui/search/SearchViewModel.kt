package com.yourname.englishbangladictionary.ui.search

import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.createSavedStateHandle
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.CreationExtras
import com.yourname.englishbangladictionary.data.user.UserRepository
import com.yourname.englishbangladictionary.domain.search.InMemorySearchIndex
import com.yourname.englishbangladictionary.domain.search.IndexedHeadword
import com.yourname.englishbangladictionary.domain.search.SearchEngine
import com.yourname.englishbangladictionary.domain.search.SearchResponse
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOn
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class SearchUiState(
    val query: String = "",
    val isIndexReady: Boolean = false,
    val response: SearchResponse = SearchResponse(query = "", results = emptyList()),
    val recentWords: List<IndexedHeadword> = emptyList(),
)

@OptIn(ExperimentalCoroutinesApi::class)
class SearchViewModel(
    private val savedStateHandle: SavedStateHandle,
    private val searchIndex: InMemorySearchIndex,
    private val searchEngine: SearchEngine,
    private val userRepository: UserRepository,
) : ViewModel() {

    private val queryFlow: StateFlow<String> = savedStateHandle.getStateFlow(KEY_QUERY, "")

    private val searchResponseFlow = combine(queryFlow, searchIndex.snapshot) { q, snap -> q to snap }
        .flatMapLatest { (q, snap) ->
            flow {
                if (snap == null) {
                    emit(SearchResponse(query = q, results = emptyList()))
                } else {
                    emit(searchEngine.search(q, snap))
                }
            }.flowOn(Dispatchers.Default)
        }

    val uiState: StateFlow<SearchUiState> = combine(
        queryFlow,
        searchIndex.snapshot,
        searchResponseFlow,
        userRepository.observeRecentHistory(limit = 8),
    ) { query, snapshot, response, recent ->
        val recentHeadwords = if (snapshot == null) {
            emptyList()
        } else {
            recent.mapNotNull { snapshot.byKey[it.entryKey] }
        }
        SearchUiState(
            query = query,
            isIndexReady = snapshot != null,
            response = response,
            recentWords = recentHeadwords,
        )
    }.stateIn(
        scope = viewModelScope,
        started = SharingStarted.WhileSubscribed(5_000),
        initialValue = SearchUiState(),
    )

    init {
        viewModelScope.launch(Dispatchers.IO) {
            searchIndex.ensureLoaded()
        }
    }

    fun onQueryChange(newQuery: String) {
        savedStateHandle[KEY_QUERY] = newQuery
    }

    companion object {
        private const val KEY_QUERY = "search_query"

        fun factory(
            searchIndex: InMemorySearchIndex,
            searchEngine: SearchEngine,
            userRepository: UserRepository,
        ): ViewModelProvider.Factory = object : ViewModelProvider.Factory {
            @Suppress("UNCHECKED_CAST")
            override fun <T : ViewModel> create(modelClass: Class<T>, extras: CreationExtras): T {
                val handle = extras.createSavedStateHandle()
                return SearchViewModel(handle, searchIndex, searchEngine, userRepository) as T
            }
        }
    }
}
