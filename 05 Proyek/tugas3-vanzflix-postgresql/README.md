# Tugas 3 Pemweb: VANZFLIX dengan FastAPI + PostgreSQL

**Nama:** Ivan Nandira Mangunang  
**NIM:** 123140094  
**Tema UTS:** Daftar Tontonan Film dan Serial (VANZFLIX)

## Diagram Relasi Tabel

```mermaid
erDiagram
    kategori ||--o{ item : memiliki
    kategori {
        int id PK
        varchar(50) nama UK
    }
    item {
        int id PK
        text judul
        int kategori_id FK
        text sutradara
        int tahun_rilis
        numeric rating
    }
```

## Cara Menjalankan Backend

1. Buat database PostgreSQL `vanzflix_123140094`.
2. Masuk ke `backend/`, salin `.env.example` menjadi `.env`, dan isi `DATABASE_URL`.
3. Pasang dependensi Python:
   ```bash
   pip install -r requirements.txt
   ```
4. Jalankan migrasi Alembic dan isi data awal:
   ```bash
   alembic upgrade head
   psql -d vanzflix_123140094 -f seed.sql
   ```
5. Jalankan server FastAPI:
   ```bash
   uvicorn app.main:app --reload
   ```

## Cara Menjalankan Frontend

1. Masuk ke `frontend/`:
   ```bash
   npm install
   npm run dev
   ```
2. Frontend berjalan di `http://localhost:5173` dan mengambil data langsung dari `http://localhost:8000/items` menggunakan `fetch` (tanpa `localStorage`).

