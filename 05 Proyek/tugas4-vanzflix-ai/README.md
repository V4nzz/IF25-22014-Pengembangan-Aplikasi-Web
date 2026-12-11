# Tugas 4 Pemweb: Fitur AI pada Website UTS VANZFLIX

**Nama:** Ivan Nandira Mangunang  
**NIM:** 123140094  
**Fitur AI:** Saran Kategori & Ringkasan Film (`POST /items/ai-saran`)

## Alasan Memilih Alat (Tiga Pertanyaan)

1. **Apakah butuh pemahaman/generasi bahasa alami yang fleksibel?**  
   Ya. Pengguna menuliskan judul dan catatan/sinopsis bebas yang bervariasi, sehingga dibutuhkan model bahasa (LLM) lewat endpoint API OpenAI-compatible (`/chat/completions`) dibanding aturan keyword kaku semata, sambil tetap menyediakan `LLM_MODE=tiruan` untuk pengujian lokal tanpa koneksi eksternal.
2. **Bagaimana privasi dan keamanan kredensial dijaga?**  
   Kunci API (`LLM_API_KEY`) dan konfigurasi URL hanya disimpan pada file `.env` di sisi backend FastAPI (di-ignore Git via `.gitignore`) dan tidak pernah dikirim ke browser/React. Data yang dikirim hanya judul dan catatan film non-sensitif.
3. **Bagaimana keandalan, biaya, dan kontrol terhadap keluaran AI?**  
   Keluaran model divalidasi ketat dengan Pydantic (`SaranFilmOut`: kategori `Literal` dari 5 genre valid dan batas panjang ringkasan). Jika layanan AI gagal atau format keluaran tidak sesuai, backend mengembalikan status `502`. Di sisi React, UI menampilkan status memuat, tombol **Batalkan** (`AbortController`), label **Dibuat AI**, serta kolom ringkasan & kategori yang dapat diedit pengguna sebelum disimpan ke PostgreSQL.
