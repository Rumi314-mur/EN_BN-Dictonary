package com.yourname.englishbangladictionary.ui.detail

import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.automirrored.rounded.VolumeUp
import androidx.compose.material.icons.rounded.Bookmark
import androidx.compose.material.icons.rounded.BookmarkBorder
import androidx.compose.material.icons.rounded.ContentCopy
import androidx.compose.material.icons.rounded.Share
import androidx.compose.material3.AssistChip
import androidx.compose.material3.AssistChipDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.FilterChipDefaults
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import com.yourname.englishbangladictionary.R
import com.yourname.englishbangladictionary.data.dictionary.Accent
import com.yourname.englishbangladictionary.data.dictionary.WordDetail
import com.yourname.englishbangladictionary.data.dictionary.WordForm
import com.yourname.englishbangladictionary.data.dictionary.WordRelation
import com.yourname.englishbangladictionary.data.dictionary.WordSense
import com.yourname.englishbangladictionary.ui.theme.LocalDictionaryTextStyles
import java.util.Locale

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun WordDetailScreen(
    uiState: WordDetailUiState,
    onBack: () -> Unit,
    onToggleBookmark: () -> Unit,
    onSelectAccent: (Accent) -> Unit,
    onSpeakWord: (WordDetail, Accent) -> Unit,
    onOpenWord: (String) -> Unit,
    onCopiedFeedback: (String) -> Unit,
    modifier: Modifier = Modifier,
) {
    val context = LocalContext.current
    val copiedMsg = stringResource(R.string.detail_copied)

    Column(modifier = modifier.fillMaxSize()) {
        TopAppBar(
            title = {},
            navigationIcon = {
                IconButton(onClick = onBack) {
                    Icon(
                        imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                        contentDescription = stringResource(R.string.cd_back),
                    )
                }
            },
            actions = {
                val detail = uiState.detail
                if (detail != null) {
                    IconButton(onClick = onToggleBookmark) {
                        Icon(
                            imageVector = if (uiState.isBookmarked) {
                                Icons.Rounded.Bookmark
                            } else {
                                Icons.Rounded.BookmarkBorder
                            },
                            contentDescription = if (uiState.isBookmarked) {
                                stringResource(R.string.cd_remove_bookmark)
                            } else {
                                stringResource(R.string.cd_add_bookmark)
                            },
                            tint = if (uiState.isBookmarked) {
                                MaterialTheme.colorScheme.primary
                            } else {
                                MaterialTheme.colorScheme.onBackground
                            },
                        )
                    }
                    IconButton(
                        onClick = {
                            val card = WordCardFormatter.formatPlainText(detail, uiState.selectedAccent)
                            val clipboard = context.getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
                            clipboard.setPrimaryClip(ClipData.newPlainText(detail.headword, card))
                            onCopiedFeedback(copiedMsg)
                        },
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.ContentCopy,
                            contentDescription = stringResource(R.string.cd_copy_word),
                        )
                    }
                    IconButton(
                        onClick = {
                            val card = WordCardFormatter.formatPlainText(detail, uiState.selectedAccent)
                            val shareIntent = Intent(Intent.ACTION_SEND).apply {
                                type = "text/plain"
                                putExtra(Intent.EXTRA_SUBJECT, detail.headword)
                                putExtra(Intent.EXTRA_TEXT, card)
                            }
                            runCatching {
                                context.startActivity(Intent.createChooser(shareIntent, detail.headword))
                            }
                        },
                    ) {
                        Icon(
                            imageVector = Icons.Rounded.Share,
                            contentDescription = stringResource(R.string.cd_share_word),
                        )
                    }
                }
            },
            colors = TopAppBarDefaults.topAppBarColors(
                containerColor = MaterialTheme.colorScheme.background,
            ),
        )

        when {
            uiState.isLoading -> {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center,
                ) {
                    CircularProgressIndicator(color = MaterialTheme.colorScheme.primary)
                }
            }

            uiState.detail == null -> {
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(20.dp),
                    contentAlignment = Alignment.Center,
                ) {
                    Text(
                        text = stringResource(R.string.detail_not_found),
                        style = MaterialTheme.typography.bodyLarge,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            }

            else -> {
                WordDetailContent(
                    detail = uiState.detail,
                    selectedAccent = uiState.selectedAccent,
                    onSelectAccent = onSelectAccent,
                    onSpeak = { onSpeakWord(uiState.detail, uiState.selectedAccent) },
                    onOpenWord = onOpenWord,
                )
            }
        }
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun WordDetailContent(
    detail: WordDetail,
    selectedAccent: Accent,
    onSelectAccent: (Accent) -> Unit,
    onSpeak: () -> Unit,
    onOpenWord: (String) -> Unit,
) {
    val dictStyles = LocalDictionaryTextStyles.current
    val activeIpa = when (selectedAccent) {
        Accent.US -> detail.ipaUs ?: detail.ipaUk
        Accent.UK -> detail.ipaUk ?: detail.ipaUs
    }

    LazyColumn(
        modifier = Modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 4.dp, bottom = 36.dp),
        verticalArrangement = Arrangement.spacedBy(20.dp),
    ) {
        // Header: headword, IPA, Bangla phonetic, large speaker button + US/UK toggle
        item(key = "header") {
            Column(modifier = Modifier.fillMaxWidth()) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.Top,
                    horizontalArrangement = Arrangement.SpaceBetween,
                ) {
                    Column(modifier = Modifier.weight(1f)) {
                        Text(
                            text = detail.headword,
                            style = dictStyles.headword,
                            color = MaterialTheme.colorScheme.onBackground,
                        )
                        Spacer(modifier = Modifier.height(6.dp))
                        if (!activeIpa.isNullOrBlank()) {
                            Text(
                                text = activeIpa,
                                style = dictStyles.ipa,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                        if (!detail.bnPhonetic.isNullOrBlank()) {
                            Spacer(modifier = Modifier.height(4.dp))
                            Text(
                                text = detail.bnPhonetic,
                                style = dictStyles.exampleBangla,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                    }

                    Spacer(modifier = Modifier.width(12.dp))

                    Surface(
                        onClick = onSpeak,
                        shape = CircleShape,
                        color = MaterialTheme.colorScheme.primaryContainer,
                        modifier = Modifier.size(56.dp),
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            Icon(
                                imageVector = Icons.AutoMirrored.Rounded.VolumeUp,
                                contentDescription = stringResource(R.string.cd_pronounce),
                                tint = MaterialTheme.colorScheme.primary,
                                modifier = Modifier.size(26.dp),
                            )
                        }
                    }
                }

                Spacer(modifier = Modifier.height(14.dp))

                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    FilterChip(
                        selected = selectedAccent == Accent.US,
                        onClick = { onSelectAccent(Accent.US) },
                        label = { Text(stringResource(R.string.accent_us), style = dictStyles.chipLabel) },
                        colors = FilterChipDefaults.filterChipColors(
                            selectedContainerColor = MaterialTheme.colorScheme.primaryContainer,
                            selectedLabelColor = MaterialTheme.colorScheme.primary,
                        ),
                    )
                    FilterChip(
                        selected = selectedAccent == Accent.UK,
                        onClick = { onSelectAccent(Accent.UK) },
                        label = { Text(stringResource(R.string.accent_uk), style = dictStyles.chipLabel) },
                        colors = FilterChipDefaults.filterChipColors(
                            selectedContainerColor = MaterialTheme.colorScheme.primaryContainer,
                            selectedLabelColor = MaterialTheme.colorScheme.primary,
                        ),
                    )
                }
            }
        }

        item(key = "header_divider") {
            HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
        }

        // Senses grouped by part of speech
        detail.sensesByPos.forEach { (pos, senses) ->
            item(key = "pos_$pos") {
                PosSenseGroup(pos = pos, senses = senses)
            }
        }

        // Synonyms
        if (detail.synonyms.isNotEmpty()) {
            item(key = "synonyms") {
                RelationSection(
                    title = stringResource(R.string.detail_synonyms),
                    relations = detail.synonyms,
                    onOpenWord = onOpenWord,
                )
            }
        }

        // Antonyms
        if (detail.antonyms.isNotEmpty()) {
            item(key = "antonyms") {
                RelationSection(
                    title = stringResource(R.string.detail_antonyms),
                    relations = detail.antonyms,
                    onOpenWord = onOpenWord,
                )
            }
        }

        // Word forms
        if (detail.forms.isNotEmpty()) {
            item(key = "forms") {
                WordFormsSection(forms = detail.forms)
            }
        }

        // Source / license footer
        item(key = "footer") {
            Column(modifier = Modifier.fillMaxWidth()) {
                HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
                Spacer(modifier = Modifier.height(12.dp))
                val sourcesText = detail.sources.joinToString(", ").ifBlank { "CC BY-SA 4.0" }
                Text(
                    text = stringResource(R.string.detail_source_line, sourcesText),
                    style = dictStyles.chipLabel,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
                if (detail.hasUnreviewedBangla) {
                    Spacer(modifier = Modifier.height(4.dp))
                    Text(
                        text = stringResource(R.string.detail_unreviewed_note),
                        style = dictStyles.chipLabel,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            }
        }
    }
}

@Composable
private fun PosSenseGroup(
    pos: String,
    senses: List<WordSense>,
) {
    val dictStyles = LocalDictionaryTextStyles.current
    Column(
        modifier = Modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Text(
            text = pos.replaceFirstChar { it.titlecase(Locale.ROOT) },
            style = MaterialTheme.typography.labelMedium,
            color = MaterialTheme.colorScheme.primary,
        )

        senses.forEach { sense ->
            Column(
                modifier = Modifier.fillMaxWidth(),
                verticalArrangement = Arrangement.spacedBy(6.dp),
            ) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(8.dp),
                ) {
                    Text(
                        text = "${sense.senseNo}.",
                        style = MaterialTheme.typography.titleMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    Text(
                        text = sense.bnMeaning,
                        style = dictStyles.banglaMeaning,
                        color = MaterialTheme.colorScheme.onBackground,
                        modifier = Modifier.weight(1f),
                    )
                    if (!sense.registerLabel.isNullOrBlank()) {
                        Surface(
                            shape = RoundedCornerShape(8.dp),
                            color = MaterialTheme.colorScheme.surface,
                            border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline),
                        ) {
                            Text(
                                text = sense.registerLabel,
                                style = dictStyles.chipLabel,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                                modifier = Modifier.padding(horizontal = 8.dp, vertical = 2.dp),
                            )
                        }
                    }
                }

                if (!sense.bnAlt.isNullOrBlank()) {
                    Text(
                        text = sense.bnAlt,
                        style = dictStyles.exampleBangla,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(start = 24.dp),
                    )
                }

                Text(
                    text = sense.enDefinition,
                    style = dictStyles.englishDefinition,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(start = 24.dp),
                )

                sense.examples.take(2).forEach { example ->
                    Spacer(modifier = Modifier.height(2.dp))
                    Surface(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(start = 24.dp),
                        shape = RoundedCornerShape(12.dp),
                        color = MaterialTheme.colorScheme.surface,
                        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline),
                    ) {
                        Column(
                            modifier = Modifier.padding(horizontal = 14.dp, vertical = 12.dp),
                            verticalArrangement = Arrangement.spacedBy(4.dp),
                        ) {
                            Text(
                                text = example.en,
                                style = dictStyles.exampleEnglish,
                                color = MaterialTheme.colorScheme.onSurface,
                            )
                            Text(
                                text = example.bn,
                                style = dictStyles.exampleBangla,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                    }
                }
            }
        }
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun RelationSection(
    title: String,
    relations: List<WordRelation>,
    onOpenWord: (String) -> Unit,
) {
    val dictStyles = LocalDictionaryTextStyles.current
    Column(
        modifier = Modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Text(
            text = title,
            style = MaterialTheme.typography.labelMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        FlowRow(
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            verticalArrangement = Arrangement.spacedBy(4.dp),
        ) {
            relations.forEach { rel ->
                val targetKey = rel.targetEntryKey
                AssistChip(
                    onClick = { if (targetKey != null) onOpenWord(targetKey) },
                    enabled = targetKey != null,
                    label = { Text(text = rel.text, style = dictStyles.chipLabel) },
                    colors = AssistChipDefaults.assistChipColors(
                        containerColor = MaterialTheme.colorScheme.surface,
                        labelColor = if (targetKey != null) {
                            MaterialTheme.colorScheme.primary
                        } else {
                            MaterialTheme.colorScheme.onSurfaceVariant
                        },
                    ),
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline),
                )
            }
        }
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun WordFormsSection(forms: List<WordForm>) {
    val dictStyles = LocalDictionaryTextStyles.current
    Column(
        modifier = Modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Text(
            text = stringResource(R.string.detail_word_forms),
            style = MaterialTheme.typography.labelMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        FlowRow(
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            forms.forEach { form ->
                Surface(
                    shape = RoundedCornerShape(10.dp),
                    color = MaterialTheme.colorScheme.surface,
                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline),
                ) {
                    Text(
                        text = "${form.formNorm} · ${form.formType}",
                        style = dictStyles.chipLabel,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp),
                    )
                }
            }
        }
    }
}
