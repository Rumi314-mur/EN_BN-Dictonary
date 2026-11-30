package com.yourname.englishbangladictionary.ui.navigation

import android.net.Uri
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.rounded.ArrowBack
import androidx.compose.material.icons.rounded.Bookmark
import androidx.compose.material.icons.rounded.History
import androidx.compose.material.icons.rounded.Search
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavGraph.Companion.findStartDestination
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.yourname.englishbangladictionary.AppContainer
import com.yourname.englishbangladictionary.R
import com.yourname.englishbangladictionary.ui.detail.WordDetailScreen
import com.yourname.englishbangladictionary.ui.detail.WordDetailViewModel
import com.yourname.englishbangladictionary.ui.home.HomeScreen
import com.yourname.englishbangladictionary.ui.home.HomeViewModel
import com.yourname.englishbangladictionary.ui.search.SearchScreen
import com.yourname.englishbangladictionary.ui.search.SearchViewModel
import kotlinx.coroutines.launch

object Routes {
    const val HOME = "home"
    const val SEARCH = "search"
    const val SAVED = "saved"
    const val HISTORY = "history"
    const val SETTINGS = "settings"
    const val DETAIL = "detail/{entryKey}"

    fun detail(entryKey: String): String = "detail/${Uri.encode(entryKey)}"
}

@Composable
fun DictionaryApp(container: AppContainer) {
    val navController = rememberNavController()
    val snackbarHostState = remember { SnackbarHostState() }
    val scope = rememberCoroutineScope()
    val navBackStackEntry by navController.currentBackStackEntryAsState()
    val currentRoute = navBackStackEntry?.destination?.route

    val showBottomBar = currentRoute in setOf(Routes.HOME, Routes.SAVED, Routes.HISTORY)
    val voiceSoonMsg = stringResource(R.string.voice_coming_soon)
    val audioSoonMsg = stringResource(R.string.audio_coming_soon)

    Scaffold(
        containerColor = MaterialTheme.colorScheme.background,
        snackbarHost = { SnackbarHost(hostState = snackbarHostState) },
        bottomBar = {
            if (showBottomBar) {
                NavigationBar(
                    containerColor = MaterialTheme.colorScheme.surface,
                    tonalElevation = 0.dp,
                ) {
                    NavigationBarItem(
                        selected = currentRoute == Routes.HOME,
                        onClick = {
                            navController.navigate(Routes.HOME) {
                                popUpTo(navController.graph.findStartDestination().id) {
                                    saveState = true
                                }
                                launchSingleTop = true
                                restoreState = true
                            }
                        },
                        icon = { Icon(Icons.Rounded.Search, contentDescription = null) },
                        label = { Text(stringResource(R.string.nav_search)) },
                    )
                    NavigationBarItem(
                        selected = currentRoute == Routes.SAVED,
                        onClick = {
                            navController.navigate(Routes.SAVED) {
                                popUpTo(navController.graph.findStartDestination().id) {
                                    saveState = true
                                }
                                launchSingleTop = true
                                restoreState = true
                            }
                        },
                        icon = { Icon(Icons.Rounded.Bookmark, contentDescription = null) },
                        label = { Text(stringResource(R.string.nav_saved)) },
                    )
                    NavigationBarItem(
                        selected = currentRoute == Routes.HISTORY,
                        onClick = {
                            navController.navigate(Routes.HISTORY) {
                                popUpTo(navController.graph.findStartDestination().id) {
                                    saveState = true
                                }
                                launchSingleTop = true
                                restoreState = true
                            }
                        },
                        icon = { Icon(Icons.Rounded.History, contentDescription = null) },
                        label = { Text(stringResource(R.string.nav_history)) },
                    )
                }
            }
        },
    ) { innerPadding ->
        NavHost(
            navController = navController,
            startDestination = Routes.HOME,
            modifier = Modifier.padding(innerPadding),
        ) {
            composable(Routes.HOME) {
                val vm: HomeViewModel = viewModel(
                    factory = HomeViewModel.factory(
                        dictionaryRepository = container.dictionaryRepository,
                        userRepository = container.userRepository,
                        searchIndex = container.searchIndex,
                    ),
                )
                val uiState by vm.uiState.collectAsStateWithLifecycle()
                HomeScreen(
                    uiState = uiState,
                    onOpenSearch = { navController.navigate(Routes.SEARCH) },
                    onMicClick = { scope.launch { snackbarHostState.showSnackbar(voiceSoonMsg) } },
                    onOpenWord = { key -> navController.navigate(Routes.detail(key)) },
                    onSpeakWord = { scope.launch { snackbarHostState.showSnackbar(audioSoonMsg) } },
                    onOpenSettings = { navController.navigate(Routes.SETTINGS) },
                )
            }

            composable(Routes.SEARCH) {
                val vm: SearchViewModel = viewModel(
                    factory = SearchViewModel.factory(
                        searchIndex = container.searchIndex,
                        searchEngine = container.searchEngine,
                        userRepository = container.userRepository,
                    ),
                )
                val uiState by vm.uiState.collectAsStateWithLifecycle()
                SearchScreen(
                    uiState = uiState,
                    onQueryChange = vm::onQueryChange,
                    onBack = { navController.popBackStack() },
                    onMicClick = { scope.launch { snackbarHostState.showSnackbar(voiceSoonMsg) } },
                    onOpenWord = { key -> navController.navigate(Routes.detail(key)) },
                )
            }

            composable(
                route = Routes.DETAIL,
                arguments = listOf(navArgument("entryKey") { type = NavType.StringType }),
            ) { entry ->
                val entryKey = entry.arguments?.getString("entryKey").orEmpty()
                val vm: WordDetailViewModel = viewModel(
                    key = "detail_$entryKey",
                    factory = WordDetailViewModel.factory(
                        entryKey = entryKey,
                        dictionaryRepository = container.dictionaryRepository,
                        userRepository = container.userRepository,
                    ),
                )
                val uiState by vm.uiState.collectAsStateWithLifecycle()
                WordDetailScreen(
                    uiState = uiState,
                    onBack = { navController.popBackStack() },
                    onToggleBookmark = vm::toggleBookmark,
                    onSelectAccent = vm::selectAccent,
                    onSpeakWord = { _, _ ->
                        scope.launch { snackbarHostState.showSnackbar(audioSoonMsg) }
                    },
                    onOpenWord = { targetKey -> navController.navigate(Routes.detail(targetKey)) },
                    onCopiedFeedback = { msg ->
                        scope.launch { snackbarHostState.showSnackbar(msg) }
                    },
                )
            }

            composable(Routes.SAVED) {
                SimpleEmptyTab(
                    title = stringResource(R.string.saved_empty_title),
                    body = stringResource(R.string.saved_empty_body),
                )
            }

            composable(Routes.HISTORY) {
                SimpleEmptyTab(
                    title = stringResource(R.string.history_empty_title),
                    body = stringResource(R.string.history_empty_body),
                )
            }

            composable(Routes.SETTINGS) {
                M3PlaceholderScreen(
                    title = stringResource(R.string.nav_settings),
                    body = stringResource(R.string.settings_m5_notice),
                    onBack = { navController.popBackStack() },
                )
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun M3PlaceholderScreen(
    title: String,
    body: String,
    onBack: () -> Unit,
) {
    Column(modifier = Modifier.fillMaxSize()) {
        TopAppBar(
            title = { Text(title) },
            navigationIcon = {
                IconButton(onClick = onBack) {
                    Icon(
                        imageVector = Icons.AutoMirrored.Rounded.ArrowBack,
                        contentDescription = stringResource(R.string.cd_back),
                    )
                }
            },
            colors = TopAppBarDefaults.topAppBarColors(
                containerColor = MaterialTheme.colorScheme.background,
            ),
        )
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(20.dp),
            verticalArrangement = Arrangement.Top,
        ) {
            Text(
                text = body,
                style = MaterialTheme.typography.bodyLarge,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
    }
}

@Composable
private fun SimpleEmptyTab(title: String, body: String) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(20.dp),
    ) {
        Spacer(modifier = Modifier.height(24.dp))
        Text(
            text = title,
            style = MaterialTheme.typography.titleLarge,
            color = MaterialTheme.colorScheme.onBackground,
        )
        Spacer(modifier = Modifier.height(8.dp))
        Text(
            text = body,
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
    }
}
