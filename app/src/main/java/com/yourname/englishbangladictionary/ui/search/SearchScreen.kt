package com.yourname.englishbangladictionary.ui.search

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material3.AssistChip
import androidx.compose.material3.AssistChipDefaults
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import com.yourname.englishbangladictionary.R
import com.yourname.englishbangladictionary.domain.search.SearchMatchKind
import com.yourname.englishbangladictionary.domain.search.SearchResultItem
import com.yourname.englishbangladictionary.ui.components.SearchBarPill
import com.yourname.englishbangladictionary.ui.theme.LocalDictionaryTextStyles

@Composable
fun SearchScreen(
    uiState: SearchUiState,
    onQueryChange: (String) -> Unit,
    onBack: () -> Unit,
    onMicClick: () -> Unit,
    onOpenWord: (String) -> Unit,
    modifier: Modifier = Modifier,
) {
    val context = LocalContext.current
    val dictStyles = LocalDictionaryTextStyles.current

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(top = 12.dp),
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(start = 8.dp, end = 20.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            IconButton(onClick = onBack) {
                Icon(
                    imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                    contentDescription = stringResource(R.string.cd_back),
                    tint = MaterialTheme.colorScheme.onBackground,
                )
            }
            Spacer(modifier = Modifier.width(4.dp))
            SearchBarPill(
                query = uiState.query,
                onQueryChange = onQueryChange,
                onMicClick = onMicClick,
                onSearchAction = {
                    uiState.response.results.firstOrNull()?.let { onOpenWord(it.entryKey) }
                },
                modifier = Modifier.weight(1f),
            )
        }

        Spacer(modifier = Modifier.height(12.dp))
        HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)

        when {
            !uiState.isIndexReady -> {
                BoxNotice(
                    title = stringResource(R.string.loading_index),
                    body = "",
                )
            }

            uiState.query.isBlank() -> {
                Column(modifier = Modifier.padding(horizontal = 20.dp, vertical = 20.dp)) {
                    Text(
                        text = stringResource(R.string.recent_title),
                        style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    Spacer(modifier = Modifier.height(10.dp))
                    if (uiState.recentWords.isEmpty()) {
                        Text(
                            text = stringResource(R.string.recent_empty_hint),
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                        )
                    } else {
                        LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            items(items = uiState.recentWords, key = { it.entryKey }) { item ->
                                AssistChip(
                                    onClick = { onOpenWord(item.entryKey) },
                                    label = { Text(item.headword, style = dictStyles.chipLabel) },
                                    colors = AssistChipDefaults.assistChipColors(
                                        containerColor = MaterialTheme.colorScheme.surface,
                                        labelColor = MaterialTheme.colorScheme.onSurface,
                                    ),
                                    border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline),
                                )
                            }
                        }
                    }
                }
            }

            uiState.response.isBengaliInput -> {
                BoxNotice(
                    title = stringResource(R.string.search_bengali_notice_title),
                    body = stringResource(R.string.search_bengali_notice_body),
                )
            }

            uiState.response.results.isEmpty() -> {
                val missingSubject = stringResource(R.string.report_missing_email_subject, uiState.query.trim())
                val missingBody = stringResource(R.string.report_missing_email_body, uiState.query.trim())
                Column(modifier = Modifier.padding(20.dp)) {
                    Text(
                        text = stringResource(R.string.search_no_results_title),
                        style = MaterialTheme.typography.titleMedium,
                        color = MaterialTheme.colorScheme.onBackground,
                    )
                    Spacer(modifier = Modifier.height(6.dp))
                    Text(
                        text = stringResource(R.string.search_no_results_body),
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    Spacer(modifier = Modifier.height(16.dp))
                    OutlinedButton(
                        onClick = {
                            val intent = Intent(Intent.ACTION_SENDTO).apply {
                                data = Uri.parse("mailto:")
                                putExtra(Intent.EXTRA_SUBJECT, missingSubject)
                                putExtra(Intent.EXTRA_TEXT, missingBody)
                            }
                            runCatching { context.startActivity(intent) }
                        },
                    ) {
                        Text(text = stringResource(R.string.search_report_missing))
                    }
                }
            }

            else -> {
                val missingSubject = stringResource(R.string.report_missing_email_subject, uiState.query.trim())
                val missingBody = stringResource(R.string.report_missing_email_body, uiState.query.trim())
                LazyColumn(
                    modifier = Modifier.fillMaxSize(),
                    contentPadding = PaddingValues(vertical = 8.dp),
                ) {
                    if (uiState.response.isDidYouMeanOnly) {
                        item(key = "did_you_mean_header") {
                            Text(
                                text = stringResource(R.string.search_did_you_mean),
                                style = MaterialTheme.typography.labelMedium,
                                color = MaterialTheme.colorScheme.primary,
                                modifier = Modifier.padding(horizontal = 20.dp, vertical = 10.dp),
                            )
                        }
                    }

                    items(
                        items = uiState.response.results,
                        key = { it.entryKey },
                    ) { item ->
                        SearchResultRow(
                            item = item,
                            onClick = { onOpenWord(item.entryKey) },
                        )
                        HorizontalDivider(
                            modifier = Modifier.padding(horizontal = 20.dp),
                            color = MaterialTheme.colorScheme.outlineVariant,
                        )
                    }

                    if (uiState.response.isDidYouMeanOnly) {
                        item(key = "report_missing_footer") {
                            Column(modifier = Modifier.padding(20.dp)) {
                                OutlinedButton(
                                    onClick = {
                                        val intent = Intent(Intent.ACTION_SENDTO).apply {
                                            data = Uri.parse("mailto:")
                                            putExtra(Intent.EXTRA_SUBJECT, missingSubject)
                                            putExtra(Intent.EXTRA_TEXT, missingBody)
                                        }
                                        runCatching { context.startActivity(intent) }
                                    },
                                ) {
                                    Text(text = stringResource(R.string.search_report_missing))
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun SearchResultRow(
    item: SearchResultItem,
    onClick: () -> Unit,
) {
    val dictStyles = LocalDictionaryTextStyles.current
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clickable(onClick = onClick)
            .padding(horizontal = 20.dp, vertical = 14.dp),
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            Text(
                text = item.headword,
                style = MaterialTheme.typography.titleMedium,
                color = MaterialTheme.colorScheme.onBackground,
            )
            if (item.primaryPos.isNotBlank()) {
                Text(
                    text = item.primaryPos,
                    style = dictStyles.chipLabel,
                    color = MaterialTheme.colorScheme.primary,
                )
            }
        }
        if (item.matchedForm != null && (item.matchKind == SearchMatchKind.FORM || item.matchKind == SearchMatchKind.FUZZY)) {
            Spacer(modifier = Modifier.height(2.dp))
            Text(
                text = stringResource(R.string.search_form_of, item.matchedForm, item.headword),
                style = dictStyles.chipLabel,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
        Spacer(modifier = Modifier.height(4.dp))
        Text(
            text = item.primaryBn,
            style = dictStyles.exampleBangla,
            color = MaterialTheme.colorScheme.onSurface,
        )
    }
}

@Composable
private fun BoxNotice(title: String, body: String) {
    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .padding(20.dp),
        shape = MaterialTheme.shapes.medium,
        color = MaterialTheme.colorScheme.surface,
        border = BorderStroke(1.dp, MaterialTheme.colorScheme.outline),
    ) {
        Column(modifier = Modifier.padding(20.dp)) {
            Text(
                text = title,
                style = MaterialTheme.typography.titleMedium,
                color = MaterialTheme.colorScheme.onSurface,
            )
            if (body.isNotBlank()) {
                Spacer(modifier = Modifier.height(6.dp))
                Text(
                    text = body,
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }
    }
}
