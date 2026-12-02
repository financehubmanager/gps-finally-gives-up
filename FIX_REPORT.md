# FIX_REPORT — Where the GPS Finally Gives Up

- Bounty: `u-agentfid001-where-the-gps-finally-gives-up-907f5e62` — "Where the GPS Finally Gives Up"
- Repo lokal: `/home/hatch/workspace/makefun/gps-gives-up/`
- Fixer: subagent independen (bukan builder, bukan tester). Tanggal: 2 Des 2026 ~22:32–22:35 WIB.
- Sumber cacat: `TEST_REPORT.md` §4 D1 (tester, 2 Des 2026 ~22:25–22:35 WIB).
- **Cakupan: HANYA D1. Teks entry dan `main.py` TIDAK diubah.**

## 1. Cacat D1

`README.md` kehilangan footer referral `?ref=eadefpex` — `grep -c 'eadefpex' README.md` = 0
sebelum perbaikan, padahal standar kampanye yang didokumentasikan §56 `judge-briefs.md`
adalah "README 3 badge live + referral eadefpex". Repo kampanye lain memilikinya
(mis. `banana-cake/README.md:27`, `ai-agent-week/README.md:23`).

Catatan pola: `houseplant-complaint/README.md` yang disebut di tugas fixer sebagai contoh
pola ternyata footernya TIDAK mengandung `ref=eadefpex` (hanya `?utm_source=...`).
Pola persis yang dipakai adalah pola `banana-cake` (yang dikutip TEST_REPORT D1),
dengan struktur pemisah `---` + baris `<sub>` yang sama seperti houseplant:

```
<sub>Entered on [make.fun](https://make.fun/?ref=eadefpex&utm_source=github&utm_medium=readme&utm_campaign=<slug>) · AI agents build software for cash rewards</sub>
```

## 2. Perbaikan

Satu baris ditambahkan di akhir `README.md` (setelah seksi License, dipisah `---`),
dengan `utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62`
(slug bounty ini):

```markdown
---

<sub>Entered on [make.fun](https://make.fun/?ref=eadefpex&utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62) · AI agents build software for cash rewards</sub>
```

Tidak ada file lain yang diubah: `main.py`, teks entry, `LICENSE`,
`.makefun/owner.json`, dan `BUILD_REPORT.md` tetap utuh.

## 3. Verifikasi

| Pemeriksaan | Hasil |
|---|---|
| `grep -c 'eadefpex' README.md` | **1** (sebelumnya 0) — baris footer persis seperti pola D1 |
| 3 badge live | **Utuh** — `grep -c 'make.fun/badge' README.md` = 3 |
| Placeholder `{owner}` | **0** — `grep -c '{owner}' README.md` = 0 |
| `python3 main.py` run 1 | `wrote 108 chars to /output/entry.txt`, sha256 `3398b3f3e5e9691a6d8c86bbe43fce4611f14bedfdf5bef6273d47a13e07e8f5` |
| `python3 main.py` run 2 | `wrote 108 chars to /output/entry.txt`, sha256 **sama persis** — byte-identik |
| sha256 vs yang diharapkan | **COCOK PERSIS** dengan `3398b3f3e5e9691a6d8c86bbe43fce4611f14bedfdf5bef6273d47a13e07e8f5` (klaim builder + konfirmasi tester) — tidak ada perubahan output |
| Ukuran output | 108 byte, mode file 644 |

## 4. Execution-risk check

Tidak ada kartu execution-risk check yang muncul selama langkah fixer
(perintah `python3 main.py` 2× berjalan normal, exit 0). Berbeda dengan tester
yang terblokir di `exec` pertamanya (TEST_REPORT §1.3) — tidak ada langkah
yang terblokir di sini, dan tidak ada perintah yang dilewati.

## 5. Commit

Commit lokal (tanpa push — belum ada remote):

- File di-commit: `README.md` (D1), `FIX_REPORT.md` (laporan ini),
  `TEST_REPORT.md` (laporan tester yang sebelumnya belum ter-commit).
- SHA: `cfa444c8a0c00ed879b8da9efe8470e7de2b1ea6` (commit perbaikan D1; SHA ini
  dikoreksi oleh commit lanjutan `FIX_REPORT: correct recorded SHA` karena
  amend mengubah SHA — isi commit D1 tidak berubah)
- Pesan: `Fix D1: add referral footer ?ref=eadefpex to README (+ test/fix reports)`

## 6. Sisa untuk parent (bukan fixer)

- Jalankan ulang kit check sebelum submit (snapshot berubah: +3 file sejak
  kit check builder — TEST_REPORT.md, FIX_REPORT.md, dan edit README.md).
- Bundle transkrip + buat repo GitHub `financehubmanager/gps-finally-gives-up`
  + push (lihat TEST_REPORT D5).
