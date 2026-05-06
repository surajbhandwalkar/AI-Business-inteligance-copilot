import React, { useState } from 'react'
import api from '../services/api'

export default function Upload() {
  const [file, setFile] = useState(null)
  const [status, setStatus] = useState('')
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  async function submit(e) {
    e.preventDefault()
    if (!file) return
    const form = new FormData()
    form.append('file', file)
    setError('')
    setResult(null)
    setStatus('Uploading...')
    try {
      const res = await api.post('/ingest', form)
      setStatus('Upload complete')
      setResult(res.data)
    } catch (err) {
      setStatus('Upload failed')
      setError(err?.response?.data?.detail || err.message || 'Unknown error')
    }
  }

  return (
    <section id="upload" className="glass-panel rounded-[2rem] p-6">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.28em] text-cyan-200/70">Data studio</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">Upload Documents</h2>
          <p className="mt-2 max-w-xl text-sm leading-6 text-slate-400">Bring in CSV, TXT, MD, DOCX, PPTX, or PDF files and get structured indexing output instantly.</p>
        </div>
        <div className="rounded-full border border-fuchsia-400/20 bg-fuchsia-400/10 px-3 py-1 text-xs font-semibold text-fuchsia-200">
          Auto-indexing
        </div>
      </div>

      <form onSubmit={submit} className="mt-6 space-y-4">
        <label className="flex cursor-pointer flex-col items-center justify-center rounded-[1.75rem] border border-dashed border-white/15 bg-slate-950/35 px-6 py-10 text-center transition hover:border-cyan-300/40 hover:bg-slate-950/55">
          <span className="text-base font-semibold text-white">Choose a file to upload</span>
          <span className="mt-2 text-sm leading-6 text-slate-400">Drag-and-drop style area for your next sales file or report</span>
          <span className="mt-4 rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs font-medium uppercase tracking-[0.2em] text-slate-300">
            {file ? file.name : 'CSV • PDF • DOCX • PPTX • TXT • MD'}
          </span>
          <input
            type="file"
            accept=".csv,.txt,.md,.docx,.pptx,.pdf"
            onChange={(e) => setFile(e.target.files[0])}
            className="sr-only"
          />
        </label>

        <div className="flex flex-wrap items-center gap-3">
          <button className="premium-button-primary" type="submit">Upload file</button>
          <div className="text-sm text-slate-400">Supported formats are optimized for clean business ingestion.</div>
        </div>
      </form>

      {status && <p className="mt-4 text-sm font-semibold text-cyan-200">{status}</p>}
      {error && <p className="mt-3 rounded-2xl border border-rose-400/20 bg-rose-400/10 px-4 py-3 text-sm text-rose-200">{error}</p>}
      {result && (
        <pre className="mt-4 max-h-72 overflow-auto rounded-[1.5rem] border border-white/10 bg-slate-950/60 p-4 text-xs leading-6 text-slate-200 whitespace-pre-wrap">
          {JSON.stringify(result, null, 2)}
        </pre>
      )}
    </section>
  )
}
