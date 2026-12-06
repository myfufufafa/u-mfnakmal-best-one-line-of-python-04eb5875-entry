# CANDIDATES.md — Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875)

Audit QC K1: 12 kandidat, semua diuji jalan dengan python3 3.12 (exit 0) sebelum duel.
Duel pairwise dengan kriteria juri berurutan: (1) surprising + useful, (2) surprise baca pertama,
(3) useful di luar novelty, (4) runs as written, (5) tight.

## Pemenang #1 — JWT decoder (113 char)

```python
print([__import__('json').loads(__import__('base64').urlsafe_b64decode(p+'==')) for p in input().split('.')[:2]])
```

Paste JWT → langsung dapat header + payload sebagai dict Python, tanpa buka jwt.io.
Teruji dengan token asli: `[{'alg': 'HS256', 'typ': 'JWT'}, {'sub': '1234567890', 'name': 'John Doe'}]`.

## Yang dieliminasi

| # | Kandidat | Panjang | Alasan eliminasi |
|---|---|---|---|
| 2 | One-line HTTP server | ~135 | Kalah kriteria 2: transliterasi trivial `python -m http.server`, tidak mengejutkan |
| 3 | unified_diff 2 file | 100 | Kalah kriteria 2: `diff` sudah ada; guna nyata tapi tidak mengejutkan |
| 4 | AST function lister | 141 | Kalah kriteria 3: clever tapi niche, kegunaan lebih sempit dari JWT decode |
| 5 | RPN calculator | 138 | Kalah kriteria 3: surprising + fun tapi bukan pekerjaan harian; pakai `eval` |
| 6 | Binet Fibonacci | 59 | Kalah kriteria 1: surprising tapi tanpa guna nyata |
| 7 | Password generator (secrets) | 98 | Kalah kriteria 2: pola `secrets.choice` sudah umum |
| 8 | TODO grep + nomor baris | 70 | Kalah kriteria 2: terlalu obvious |
| 9 | Countdown timer list-comp | 66 | Kalah kriteria 1 & 3: stunt tanpa pekerjaan nyata |
| 10 | Weekday dari tanggal | 92 | Kalah kriteria 2: satu panggilan strptime, tidak ada trik |
| 11 | SHA-256 file hasher | 74 | Kalah kriteria 2: satu panggilan hashlib, tidak ada trik |
| 12 | Top-10 file terbesar | 108 | Kalah kriteria 2: tidak ada trik |

## Catatan perbaikan saat uji

- C2 awal gagal: `__import__('http.server')` mengembalikan modul `http` (bukan submodule) — perlu `fromlist=['x']`.
- C3 awal gagal: `difflib.unified_diff` butuh list baris (`.readlines()`), bukan file object.
- C1 teruji langsung tanpa perbaikan: padding `'=='` selalu benar untuk segmen JWT (panjang mod 4 = 2 atau 3).
