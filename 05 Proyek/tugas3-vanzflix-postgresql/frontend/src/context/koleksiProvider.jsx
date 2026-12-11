import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    async function muat() {
      try {
        const res = await fetch(`${API_URL}/items`)
        if (!res.ok) throw new Error(`Gagal memuat data (status ${res.status})`)
        setItems(await res.json())
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }
    muat()
  }, [])

  const tambah = async (item) => {
    const payload = {
      judul: item.judul,
      kategori: item.kategori,
      sutradara: item.sutradara || null,
      tahunRilis: item.tahunRilis ? Number(item.tahunRilis) : null,
      rating: item.rating ? Number(item.rating) : null,
    }
    const res = await fetch(`${API_URL}/items`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })
    if (!res.ok) {
      const errData = await res.json().catch(() => ({}))
      const msg = Array.isArray(errData.detail)
        ? errData.detail.map((d) => d.msg).join(', ')
        : errData.detail || `Gagal menambah data (status ${res.status})`
      throw new Error(msg)
    }
    const baru = await res.json()
    setItems((lama) => [...lama, baru])
    return baru
  }

  const edit = async (id, item) => {
    const payload = {
      judul: item.judul,
      kategori: item.kategori,
      sutradara: item.sutradara || null,
      tahunRilis: item.tahunRilis ? Number(item.tahunRilis) : null,
      rating: item.rating ? Number(item.rating) : null,
    }
    const res = await fetch(`${API_URL}/items/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })
    if (!res.ok) throw new Error(`Gagal memperbarui data (status ${res.status})`)
    const terupdate = await res.json()
    setItems((lama) => lama.map((i) => (String(i.id) === String(id) ? terupdate : i)))
    return terupdate
  }

  const hapus = async (id) => {
    const res = await fetch(`${API_URL}/items/${id}`, { method: 'DELETE' })
    if (!res.ok) throw new Error(`Gagal menghapus data (status ${res.status})`)
    setItems((lama) => lama.filter((item) => String(item.id) !== String(id)))
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, edit, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}
