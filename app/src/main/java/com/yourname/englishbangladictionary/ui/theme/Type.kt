package com.yourname.englishbangladictionary.ui.theme

import androidx.compose.material3.Typography
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

/**
 * Typography tokens matching Section 6.
 * Replace SansSerif with FontFamily(Font(R.font.inter_regular), ...) and
 * FontFamily(Font(R.font.noto_sans_bengali_regular), ...) after placing subset .ttf files in res/font/.
 */
val LatinFontFamily: FontFamily = FontFamily.SansSerif
val BanglaFontFamily: FontFamily = FontFamily.SansSerif

data class DictionaryTextStyles(
    val headword: TextStyle,
    val banglaMeaning: TextStyle,
    val englishDefinition: TextStyle,
    val exampleEnglish: TextStyle,
    val exampleBangla: TextStyle,
    val ipa: TextStyle,
    val chipLabel: TextStyle,
)

fun dictionaryTextStyles(scale: Float = 1.0f): DictionaryTextStyles =
    DictionaryTextStyles(
        headword = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.SemiBold,
            fontSize = (32f * scale).sp,
            lineHeight = (38f * scale).sp,
        ),
        banglaMeaning = TextStyle(
            fontFamily = BanglaFontFamily,
            fontWeight = FontWeight.Medium,
            fontSize = (22f * scale).sp,
            lineHeight = (33f * scale).sp, // 1.5x so Bengali conjuncts and vowel signs never clip
        ),
        englishDefinition = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Normal,
            fontSize = (16f * scale).sp,
            lineHeight = (24f * scale).sp,
        ),
        exampleEnglish = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Normal,
            fontSize = (16f * scale).sp,
            lineHeight = (23f * scale).sp,
        ),
        exampleBangla = TextStyle(
            fontFamily = BanglaFontFamily,
            fontWeight = FontWeight.Normal,
            fontSize = (18f * scale).sp,
            lineHeight = (27f * scale).sp, // 1.5x line height
        ),
        ipa = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Normal,
            fontSize = (15f * scale).sp,
            lineHeight = (21f * scale).sp,
        ),
        chipLabel = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Medium,
            fontSize = (13f * scale).sp,
            lineHeight = (19f * scale).sp, // >= 1.4x for Bengali chips
        ),
    )

val LocalDictionaryTextStyles = staticCompositionLocalOf { dictionaryTextStyles(1.0f) }

fun buildAppTypography(scale: Float = 1.0f): Typography =
    Typography(
        headlineMedium = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.SemiBold,
            fontSize = (24f * scale).sp,
            lineHeight = (30f * scale).sp,
        ),
        titleLarge = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.SemiBold,
            fontSize = (20f * scale).sp,
            lineHeight = (26f * scale).sp,
        ),
        titleMedium = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Medium,
            fontSize = (16f * scale).sp,
            lineHeight = (22f * scale).sp,
        ),
        bodyLarge = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Normal,
            fontSize = (16f * scale).sp,
            lineHeight = (24f * scale).sp,
        ),
        bodyMedium = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Normal,
            fontSize = (14f * scale).sp,
            lineHeight = (21f * scale).sp,
        ),
        labelMedium = TextStyle(
            fontFamily = LatinFontFamily,
            fontWeight = FontWeight.Medium,
            fontSize = (13f * scale).sp,
            lineHeight = (18f * scale).sp,
        ),
    )
