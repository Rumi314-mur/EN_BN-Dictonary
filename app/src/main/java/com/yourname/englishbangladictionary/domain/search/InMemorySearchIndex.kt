package com.yourname.englishbangladictionary.domain.search

import com.yourname.englishbangladictionary.data.dictionary.DictionaryRepository
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext

data class SearchIndexSnapshot(
    val headwords: List<IndexedHeadword>,
    val byId: Map<Int, IndexedHeadword>,
    val byKey: Map<String, IndexedHeadword>,
    val byNorm: Map<String, List<IndexedHeadword>>,
    val formsByNorm: Map<String, List<IndexedForm>>,
    val allForms: List<IndexedForm>,
) {
    companion object {
        fun build(headwords: List<IndexedHeadword>, forms: List<IndexedForm>): SearchIndexSnapshot {
            val sorted = headwords.sortedWith(compareBy<IndexedHeadword> { it.freqRank }.thenBy { it.headwordNorm })
            val byId = HashMap<Int, IndexedHeadword>(sorted.size)
            val byKey = HashMap<String, IndexedHeadword>(sorted.size)
            val byNorm = HashMap<String, MutableList<IndexedHeadword>>(sorted.size)
            for (hw in sorted) {
                byId[hw.entryId] = hw
                byKey[hw.entryKey] = hw
                byNorm.getOrPut(hw.headwordNorm) { mutableListOf() }.add(hw)
            }
            val formsByNorm = HashMap<String, MutableList<IndexedForm>>(forms.size)
            for (form in forms) {
                if (byId.containsKey(form.entryId)) {
                    formsByNorm.getOrPut(form.formNorm) { mutableListOf() }.add(form)
                }
            }
            return SearchIndexSnapshot(
                headwords = sorted,
                byId = byId,
                byKey = byKey,
                byNorm = byNorm,
                formsByNorm = formsByNorm,
                allForms = forms.filter { byId.containsKey(it.entryId) },
            )
        }
    }
}

class InMemorySearchIndex(
    private val repository: DictionaryRepository,
    private val ioDispatcher: CoroutineDispatcher = Dispatchers.IO,
) {
    private val mutex = Mutex()
    private val _snapshot = MutableStateFlow<SearchIndexSnapshot?>(null)
    val snapshot: StateFlow<SearchIndexSnapshot?> = _snapshot.asStateFlow()

    val isReady: Boolean get() = _snapshot.value != null

    suspend fun ensureLoaded(): SearchIndexSnapshot {
        _snapshot.value?.let { return it }
        return mutex.withLock {
            _snapshot.value?.let { return@withLock it }
            val loaded = withContext(ioDispatcher) {
                val (headwords, forms) = repository.loadIndexData()
                SearchIndexSnapshot.build(headwords, forms)
            }
            _snapshot.value = loaded
            loaded
        }
    }
}
