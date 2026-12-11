import { useRef, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi'
import './Tambah.css'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
const AWAL = { judul: '', kategori: 'Drama', sutradara: '', tahunRilis: '', rating: '' }

export default function Tambah() {
  const { tambah } = useKoleksi()
  const navigate = useNavigate()
  const [form, setForm] = useState(AWAL)
  const [catatan, setCatatan] = useState('')
  const [galat, setGalat] = useState('')
  const [menyimpan, setMenyimpan] = useState(false)

  const [memuatAi, setMemuatAi] = useState(false)
  const [galatAi, setGalatAi] = useState('')
  const [hasilAi, setHasilAi] = useState(null)
  const abortRef = useRef(null)

  const ubah = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  const mintaSaranAi = async () => {
    if (form.judul.trim().length < 2) {
      setGalatAi('Isi judul film minimal 2 karakter sebelum meminta saran AI.')
      return
    }
    setGalatAi('')
    setMemuatAi(true)

    const controller = new AbortController()
    abortRef.current = controller

    try {
      const res = await fetch(`${API_URL}/items/ai-saran`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          judul: form.judul.trim(),
          catatan: catatan.trim(),
        }),
        signal: controller.signal,
      })

      if (!res.ok) {
        const errData = await res.json().catch(() => ({}))
        if (res.status === 502) {
          throw new Error(errData.detail || 'Layanan AI gagal merespons (502).')
        }
        throw new Error(errData.detail || `Permintaan AI gagal (status ${res.status}).`)
      }

      const data = await res.json()
      setForm((lama) => ({ ...lama, kategori: data.kategori }))
      setHasilAi({
        kategori: data.kategori,
        ringkasan: data.ringkasan,
        alasan: data.alasan,
      })
    } catch (err) {
      if (err.name === 'AbortError') {
        return
      }
      setGalatAi(
        err.message === 'Failed to fetch'
          ? 'Gagal terhubung ke server FastAPI untuk saran AI.'
          : err.message
      )
    } finally {
      setMemuatAi(false)
      abortRef.current = null
    }
  }

  const batalAi = () => {
    if (abortRef.current) {
      abortRef.current.abort()
    }
  }

  const simpan = async (e) => {
    e.preventDefault()
    if (form.judul.trim().length < 2) {
      setGalat('Judul wajib diisi, minimal 2 karakter')
      return
    }
    setGalat('')
    setMenyimpan(true)
    try {
      await tambah({ ...form, judul: form.judul.trim() })
      navigate('/koleksi')
    } catch (err) {
      setGalat(err.message)
    } finally {
      setMenyimpan(false)
    }
  }

  return (
    <form className='formulir' onSubmit={simpan} noValidate>
      <h1>Tambah Film</h1>

      <label htmlFor="judul">Judul</label>
      <input id="judul" name="judul" value={form.judul} onChange={ubah} />
      {galat && <p role="alert">{galat}</p>}

      <label htmlFor="catatan">Sinopsis / Catatan Singkat (untuk Saran AI)</label>
      <textarea
        id="catatan"
        rows={3}
        value={catatan}
        onChange={(e) => setCatatan(e.target.value)}
        placeholder="Misal: kisah pertarungan agen rahasia dalam misi penyelamatan..."
      />

      <div className="ai-bar">
        <button
          type="button"
          className="btn-ai"
          onClick={mintaSaranAi}
          disabled={memuatAi}
        >
          {memuatAi ? 'Meminta Saran AI...' : 'Minta Saran AI'}
        </button>

        {memuatAi && (
          <button type="button" className="btn-batal" onClick={batalAi}>
            Batalkan
          </button>
        )}
      </div>

      {memuatAi && (
        <p className="ai-status">
          Menghubungi layanan AI untuk saran kategori &amp; ringkasan (perkiraan ~1–3 detik)...
        </p>
      )}

      {galatAi && <p role="alert">{galatAi}</p>}

      {hasilAi && (
        <div className="ai-hasil">
          <span className="badge-ai">Dibuat AI &mdash; bisa diedit</span>
          <p className="ai-alasan">{hasilAi.alasan}</p>
          <label htmlFor="ringkasan-ai">Ringkasan AI (Dapat Diedit)</label>
          <textarea
            id="ringkasan-ai"
            rows={2}
            value={hasilAi.ringkasan}
            onChange={(e) => setHasilAi({ ...hasilAi, ringkasan: e.target.value })}
          />
        </div>
      )}

      <label htmlFor="kategori">Kategori</label>
      <select id="kategori" name="kategori" value={form.kategori} onChange={ubah}>
        <option>Drama</option>
        <option>Animasi</option>
        <option>Horror</option>
        <option>Aksi</option>
        <option>Komedi</option>
      </select>

      <label htmlFor="sutradara">Sutradara</label>
      <input id="sutradara" name="sutradara" value={form.sutradara} onChange={ubah} />

      <label htmlFor="tahunRilis">Tahun Rilis</label>
      <input id="tahunRilis" name="tahunRilis" type="number" value={form.tahunRilis} onChange={ubah} />

      <label htmlFor="rating">Rating</label>
      <input id="rating" name="rating" type="number" step="0.1" value={form.rating} onChange={ubah} />

      <button type="submit" disabled={menyimpan}>
        {menyimpan ? 'Menyimpan...' : 'Simpan'}
      </button>
    </form>
  )
}
