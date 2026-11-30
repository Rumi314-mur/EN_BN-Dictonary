package com.yourname.englishbangladictionary

import android.app.Application

class DictionaryApplication : Application() {
    lateinit var container: AppContainer
        private set

    override fun onCreate() {
        super.onCreate()
        container = AppContainer(this)
        container.warmUpIndexAsync()
    }
}
