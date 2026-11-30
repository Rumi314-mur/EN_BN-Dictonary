# English to Bangla Dictionary

An offline-first Android dictionary for Bangla speakers (students, job seekers, and English learners). Works completely offline with no `INTERNET` permission.

---

## How to Build & Install the Debug APK via GitHub Actions (English)

1. **Unzip** `english-to-bangla-dictionary.zip`. Inside you will see a folder named `english-to-bangla-dictionary/`.
2. **Upload the CONTENTS of that folder** to a new GitHub repository so that `.github/`, `app/`, `tools/`, `build.gradle.kts`, and `gradlew` sit at the **root** of the repository.
   - **Important if uploading via the GitHub website**: some browsers skip hidden folders starting with a dot (like `.github`). If `.github/workflows/build-debug-apk.yml` is missing after upload, click **Add file → Create new file**, type `.github/workflows/build-debug-apk.yml` as the file name, and paste the workflow contents from this ZIP.
3. Open the **Actions** tab in your GitHub repository and wait for the **Build Debug APK** workflow to finish with a **green tick**.
4. Click the latest workflow run, scroll to **Artifacts**, and download **`english-to-bangla-dictionary-debug-apk`** (a ZIP file; you must be signed into GitHub to download).
5. **Extract** the downloaded artifact ZIP to get the `.apk` file.
6. Copy/open the `.apk` on your Android phone, allow **"Install unknown apps"** for your browser or file manager if prompted, and tap **Install**.
   - **Note**: A debug APK uses the default debug signing key. You must **uninstall** the debug app before installing a future release APK signed with a different key.

---

## গিটহাব অ্যাকশনস থেকে ডিবাগ APK তৈরি ও ইনস্টল করার নিয়ম (বাংলা)

১. প্রথমে `english-to-bangla-dictionary.zip` ফাইলটি **Unzip** করুন। ভেতরে `english-to-bangla-dictionary/` নামে একটি ফোল্ডার পাবেন।
২. নতুন একটি GitHub রিপোজিটরি তৈরি করে ওই ফোল্ডারের **ভেতরের সব ফাইল ও ফোল্ডার** আপলোড করুন—যাতে `.github/`, `app/`, `tools/`, `build.gradle.kts` এবং `gradlew` রিপোজিটরির একদম **রুট (root)**-এ থাকে।
   - **ওয়েবসাইট দিয়ে আপলোড করলে সতর্কতা**: অনেক সময় ব্রাউজার ডট (`.`) দিয়ে শুরু হওয়া ফোল্ডার (`.github`) বাদ দিয়ে দেয়। আপলোডের পর `.github/workflows/build-debug-apk.yml` ফাইলটি না দেখা গেলে **Add file → Create new file**-এ ক্লিক করে নাম লিখুন `.github/workflows/build-debug-apk.yml` এবং ZIP থেকে ওই ফাইলের লেখা কপি-পেস্ট করে সেভ করুন।
৩. রিপোজিটরির **Actions** ট্যাবে যান এবং **Build Debug APK** ওয়ার্কফ্লোটির পাশে **সবুজ টিক চিহ্ন** আসা পর্যন্ত অপেক্ষা করুন।
৪. সর্বশেষ রান-টিতে ক্লিক করুন, নিচে **Artifacts** অংশে গিয়ে **`english-to-bangla-dictionary-debug-apk`** ডাউনলোড করুন (ডাউনলোড করতে GitHub-এ লগইন করা থাকতে হবে)।
৫. ডাউনলোড করা ZIP ফাইলটি **Extract** করলে `.apk` ফাইলটি পাবেন।
৬. আপনার অ্যান্ড্রয়েড ফোনে `.apk` ফাইলটি খুলুন, প্রয়োজন হলে **"Install unknown apps"** অনুমতি দিন এবং **Install** করুন।
   - **নোট**: ডিবাগ APK একটি ডিবাগ কী দিয়ে সাইন করা। পরে আলাদা কী দিয়ে সাইন করা রিলিজ APK ইনস্টল করার আগে ডিবাগ অ্যাপটি **আনইনস্টল** করে নিতে হবে।

---

## Toolchain Versions

- **JDK**: 17 (Temurin)
- **Gradle**: 8.9
- **Android Gradle Plugin (AGP)**: 8.7.3
- **Kotlin / Compose Compiler Plugin**: 2.0.21
- **KSP**: 2.0.21-1.0.28
- **Compose BOM**: 2025.01.00
- **Room**: 2.6.1 | **Navigation Compose**: 2.8.5 | **DataStore**: 1.1.1 | **WorkManager**: 2.10.0
- **SDK**: `minSdk = 24`, `compileSdk = 35`, `targetSdk = 35`

## Generating Full 5,000+ Headword Data & Optional Bundled Fonts

This starter package ships a 220-entry `app/src/main/assets/dictionary.db` (`0.1.0-starter`) with no audio packs so CI builds cleanly right away. To generate the full 5,000+ headword database and optional Opus audio packs:

```bash
pip install -r tools/requirements.txt
python3 -m nltk.downloader wordnet
python3 tools/build_all.py --mode full \
  --kaikki /path/to/kaikki.org-dictionary-English.jsonl \
  --tatoeba /path/to/tatoeba_en_bn.tsv
```

To bundle Inter and Noto Sans Bengali fonts, download the OFL `.ttf` files into `app/src/main/res/font/` and update `LatinFontFamily` / `BanglaFontFamily` in `ui/theme/Type.kt`.
