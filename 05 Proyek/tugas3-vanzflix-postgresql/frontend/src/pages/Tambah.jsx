import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi'
import './Tambah.css'

const AWAL = { judul: '', kategori: 'Drama', sutradara: '', tahunRilis: '', rating: '' }

export default function Tambah() {
  const { tambah } = useKoleksi()
  const navigate = useNavigate()
  const [form, setForm] = useState(AWAL)
  const [galat, setGalat] = useState('')
  const [menyimpan, setMenyimpan] = useState(false)

  const ubah = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  const simpan = async (e) => {
    e.preventDefault()
    if (form.judul.trim().length < 3) {
      setGalat('Judul wajib diisi, minimal 3 karakter')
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
      <input id="judul" name="judul" value={form.judul} onChange={ubah}/>
      {galat && <p role="alert">{galat}</p>}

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
