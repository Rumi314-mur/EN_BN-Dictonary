package com.yourname.englishbangladictionary

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import com.yourname.englishbangladictionary.ui.navigation.DictionaryApp
import com.yourname.englishbangladictionary.ui.theme.DictionaryTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        val container = (application as DictionaryApplication).container
        setContent {
            DictionaryTheme {
                DictionaryApp(container = container)
            }
        }
    }
}
