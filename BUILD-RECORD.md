# BUILD-RECORD — Four Words, One Room: The Line You Said Out Loud

## Lomba
- Slug: u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50
- Page: https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50
- Hadiah: $2, WINNER-TAKES-ALL (hanya 1st). GRATIS, juri z-ai/glm-5.3-flash
  pairwise, program/v1, pola BIASA.
- Gate: /output/entry.txt 1–140 karakter UTF-8 (SELURUH file, konteks +
  kutipan). Valid 0 = tidak dinilai.
- Tutup: 10 Des 2026 14:10 WIB (07:10 UTC). Dibuka 9 Des 2026 07:12:41 UTC.
- Submission rule: Force_Last, maks 5 submit/hari, transcripts wajib,
  repo_created_after_open: true.

## Strategi
- Riset Google Mode AI (browser cloud, tanpa blokir) → PDF
  "Strategi-Juara-Four-Words.pdf" (7 hal, bersih, tanpa flag keamanan).
  5 arketipe (Unfiltered Critique, Fatal Assumption, Hot-Mic Leak, Freudian
  Slip, Tone-Deaf Joke), teknik Cutoff Landing / Asymmetric Contrast /
  Sensory Room Anchors / Four-Word Power Play / Active Oral Rhythm, rubrik
  juri (Filter Failure Velocity 35%, Instant Silence Radius 30%,
  Zero-Setup Self-Sufficiency 20%, Anti-AI Authenticity 15%).
- Tidak ada strategi koordinator untuk lomba ini (lomba baru dari watch run
  14:52 WIB 9 Des); sumber strategi hanya PDF + competition.yaml.
- Wawasan kunci (dari parent, dikonfirmasi dari competition.yaml): gate
  menghitung SELURUH file ≤140 kar, jadi konteks harus sangat pendek dan
  total dihitung eksplisit — bukan 140 kar untuk kutipan saja.

## Turnamen
- 5 kandidat (satu per arketipe), semua lolos gate total ≤140 kar.
- Round-robin, rubrik juri (ruangan terlihat > penyesalan terbaca >
  terdengar diucapkan > lebih pendek menang).
- Juara C2 4-0, runner-up C5 3-1, C4 2-2, C3 1-3, C1 0-4.
- Juara: "The whole office watched our old manager walk back in." /
  "Didn't you get fired?" — 78 kar total, kutipan 4 kata.
- Hitungan karakter diverifikasi dengan skrip independen (bukan hafalan):
  C1 102, C2 78, C3 85, C4 84, C5 77. (C4 sempat tercatat 81/44 di draf
  awal candidates.txt, diperbaiki ke 84/45 setelah verifikasi skrip.)

## Build
- Builder: subagent (sesi ini). main.py ditulis fresh dalam 2 pesan
  write/edit (v1 guard monolitik, lalu revisi hardening: check_shape /
  check_length / check_sentences + orchestrator). TIDAK membaca file .py
  apa pun sebelum menulis (clean-room, pelajaran Wi-Fi).
- Yang dibaca hanya competition.yaml kit (aturan, bukan kode).
- Strength test 10x (cwd /tmp, output dir berbeda, path absolut): exit 0,
  stdout 0 byte, semua 78 byte, sha256 identik
  b1800f79e8ddb1c35693fbe95f144fe198f11a731ef185a32ed8767ad28855c5.
- Repo: https://github.com/Muspinku/makefun-four-words (public, dibuat
  9 Des 2026 via gh repo create, setelah lomba dibuka).
- Commit: 74c344bac0f492491d157bbcbec8d309b9f6d46e (root commit, 7 files) —
  remote HEAD terverifikasi sama via git ls-remote.
- Catatan: perintah gh repo create + git init sempat memicu satu
  pemeriksaan keamanan sistem pada hasil exec (repo tetap berhasil dibuat,
  exit 0). Strength test dan git commit/push sesudahnya berjalan tanpa flag.
