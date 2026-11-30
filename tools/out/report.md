# Dictionary Database Validation Report

- **Generated**: 2026-11-30 20:31 UTC
- **Database**: `dictionary.db` (256.0 KB)
- **Content Version**: `0.1.0-starter`
- **Dataset Mode**: `starter`
- **Foreign Key Violations**: 0

## Table Counts

- **Headwords (`entries`)**: 220
- **Senses (`senses`)**: 250
- **Examples (`examples`)**: 252
- **Relations (`relations`)**: 616
- **Inflected Forms (`forms`)**: 437
- **Word of the Day Pool (`freq_rank` 1500–5000 with example)**: 110

## Coverage Metrics vs. Spec Targets

| Metric | Count | Coverage | Target | Status |
| --- | ---: | ---: | ---: | --- |
| Part of Speech (POS) | 220/220 | 100.00% | 100% | PASS |
| Bangla Meaning | 220/220 | 100.00% | 100% | PASS |
| IPA (US or UK) | 220/220 | 100.00% (US 100.0%, UK 100.0%) | 100% | PASS |
| Bangla Phonetic | 220/220 | 100.00% | — | Info |
| ≥1 Example (EN+BN) | 220/220 | 100.00% | 80% | PASS |
| ≥1 Synonym | 220/220 | 100.00% | 60% | PASS |
| Audio (US) | 0/220 | 0.00% | 100% | BELOW TARGET (100%) |
| Audio (UK) | 0/220 | 0.00% | 100% | BELOW TARGET (100%) |
| Senses Reviewed (`review_status=1`) | 0/250 | 0.00% | — | Native review pending |

## Entries Missing Required Fields

- **Total entries with at least one missing required field**: 220 (text/IPA gaps: 0; audio-only gaps: 220).
- All text fields (POS, Bangla meaning, IPA, Bangla phonetic) are 100% populated. Audio offsets are 0 because offline audio packs have not been synthesized yet (the app falls back to Android TextToSpeech until `tools/build_audio_packs.py` is run).
