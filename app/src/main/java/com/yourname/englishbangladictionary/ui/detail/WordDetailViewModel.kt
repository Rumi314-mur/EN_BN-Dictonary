package com.yourname.englishbangladictionary.ui.detail

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import com.yourname.englishbangladictionary.data.dictionary.Accent
import com.yourname.englishbangladictionary.data.dictionary.DictionaryRepository
import com.yourname.englishbangladictionary.data.dictionary.WordDetail
import com.yourname.englishbangladictionary.data.user.UserRepository
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class WordDetailUiState(
    val isLoading: Boolean = true,
    val detail: WordDetail? = null,
    val isBookmarked: Boolean = false,
    val selectedAccent: Accent = Accent.US,
)

class WordDetailViewModel(
    private val entryKey: String,
    private val dictionaryRepository: DictionaryRepository,
    private val userRepository: UserRepository,
    initialAccent: Accent = Accent.US,
) : ViewModel() {

    private val isLoading = MutableStateFlow(true)
    private val detailFlow = MutableStateFlow<WordDetail?>(null)
    private val selectedAccent = MutableStateFlow(initialAccent)

    val uiState: StateFlow<WordDetailUiState> = combine(
        isLoading,
        detailFlow,
        userRepository.observeIsBookmarked(entryKey),
        selectedAccent,
    ) { loading, detail, bookmarked, accent ->
        WordDetailUiState(
            isLoading = loading,
            detail = detail,
            isBookmarked = bookmarked,
            selectedAccent = accent,
        )
    }.stateIn(
        scope = viewModelScope,
        started = SharingStarted.WhileSubscribed(5_000),
        initialValue = WordDetailUiState(selectedAccent = initialAccent),
    )

    init {
        viewModelScope.launch(Dispatchers.IO) {
            val loaded = dictionaryRepository.getWordDetail(entryKey)
            detailFlow.value = loaded
            isLoading.value = false
            if (loaded != null) {
                userRepository.recordHistoryView(loaded.entryKey)
            }
        }
    }

    fun selectAccent(accent: Accent) {
        selectedAccent.value = accent
    }

    fun toggleBookmark() {
        val current = uiState.value.isBookmarked
        viewModelScope.launch(Dispatchers.IO) {
            userRepository.setBookmarked(entryKey, !current)
        }
    }

    companion object {
        fun factory(
            entryKey: String,
            dictionaryRepository: DictionaryRepository,
            userRepository: UserRepository,
            initialAccent: Accent = Accent.US,
        ): ViewModelProvider.Factory = object : ViewModelProvider.Factory {
            @Suppress("UNCHECKED_CAST")
            override fun <T : ViewModel> create(modelClass: Class<T>): T =
                WordDetailViewModel(entryKey, dictionaryRepository, userRepository, initialAccent) as T
        }
    }
}
