# AUDIT — Four Words, One Room: The Line You Said Out Loud

## 1. Aturan (100%)
- Gate: SELURUH /output/entry.txt 1–140 karakter UTF-8, bukan hanya spasi.
  Juara: 78 karakter total (konteks 54 + newline 1 + kutipan 23). LOLOS.
- Format: Baris 1 = satu kalimat konteks. Baris 2 = kutipan dalam tanda kutip
  ganda. Tidak ada teks lain. LOLOS (tepat 2 baris, tanpa trailing newline).
- Kutipan ≤140 karakter: 23 karakter. LOLOS.
- Nol proper noun: tidak ada nama orang, perusahaan, atau merek. Konteks
  memakai kata peran umum ("office", "manager", "panel"). LOLOS.
- Bahasa Inggris, terdengar diucapkan (kontraksi "Didn't"). LOLOS.
- Repo dibuat setelah lomba dibuka (9 Des 07:12:41 UTC). LOLOS.
- Lisensi MIT, repo public, homepage = URL bounty. LOLOS.

## 2. Kode
- Deterministik, stdlib-only (os, stat), tanpa LLM, tanpa stdout.
- main.py ditulis fresh dalam 2 pesan write/edit (v1 guard monolitik, lalu
  revisi hardening yang memecah jadi check_shape / check_length /
  check_sentences + orchestrator check_entry).
- Guard fail-closed: total 1–140 kar, tepat 2 baris, konteks tepat 1 kalimat
  (1 titik, diakhiri titik), kutipan dibungkus tanda kutip ganda dan tidak
  kosong, heuristik proper noun (hanya kata pertama tiap baris dan "I" boleh
  kapital).
- Output: tulis ke /output/entry.txt atau $MAKEFUN_OUTPUT_DIR/entry.txt,
  tanpa trailing newline, baca-balik verifikasi byte-identik, chmod 0644.

## 3. Hasil
- Juara: "The whole office watched our old manager walk back in." /
  "Didn't you get fired?" — 78 kar total, kutipan 4 kata (literally four
  words, resonansi dengan judul lomba).
- Turnamen 5 kandidat (satu per arketipe PDF), round-robin: juara 4-0,
  runner-up C5 3-1. Juara menang 2-0 atas semua challenger.
- Strength test 10x: exit 0, stdout 0 byte, semua 78 byte, sha256 identik
  b1800f79e8ddb1c35693fbe95f144fe198f11a731ef185a32ed8767ad28855c5.
- Verifikasi hitungan karakter dengan skrip independen (bukan dari memori):
  C1 102, C2 78, C3 85, C4 84, C5 77.

## 4. Bukti submit
- Repo: https://github.com/Muspinku/makefun-four-words (public)
- README dengan 3 badge live make.fun, LICENSE MIT, .makefun/owner.json
  (wallet AVM5Fti6fpQ3XHuxtoxzxCotLU7ghJuHk9QA2uqjBNoW).
- candidates.txt (5 kandidat + catatan duel + skor turnamen),
  BUILD-RECORD.md, AUDIT.md ini.

## 3 Kelemahan Terbesar + Perbaikan
1. **Total ≤140 kar untuk konteks + kutipan (bukan kutipan saja).**
   PDF sempat memberi kesan sweet spot 35–95 kar hanya untuk kutipan, tapi
   gate menghitung SELURUH file. Perbaikan: konteks dipadatkan ke 8–12 kata
   dan total file dihitung eksplisit (78 kar, margin 62 kar dari batas).
2. **"Old manager" ambigu (mantan vs. lanjut usia).**
   "Old manager" bisa dibaca sebagai manajer lanjut usia, bukan mantan
   manajer. Perbaikan: konteks "walk back in" menegaskan ia kembali setelah
   pergi, jadi "old manager" terbaca sebagai mantan manajer; "Didn't you get
   fired?" hanya masuk akal kalau ia sempat pergi. Diterima dengan risiko
   kecil ini karena "former" menambah 3 karakter dan "old" adalah bahasa
   lisan yang natural ("my old manager").
3. **Konteks C4 (Freudian Slip) awalnya hanya 2 orang (panel), bukan ruangan.**
   Arketipe 4 awalnya memakai "recruiter" (wawancara 1 lawan 1), yang lemah
   untuk premis "One Room". Perbaikan: diubah ke "The panel" (beberapa
   pewawancara) agar ada saksi jamak. C4 tetap kalah dari juara karena
   penyesalannya kurang membungkam ruangan dibanding C2.
