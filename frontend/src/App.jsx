import React from "react";
import Header from './components/Header'
import Dashboard from './components/Dashboard'
import Chat from './components/Chat'
import Upload from './pages/Upload'

export default function App() {
  return (
    <div id="top" className="min-h-screen text-slate-100">
      <div className="pointer-events-none fixed inset-0 overflow-hidden">
        <div className="absolute left-[-10%] top-[-12%] h-80 w-80 rounded-full bg-cyan-400/10 blur-3xl" />
        <div className="absolute right-[-8%] top-24 h-96 w-96 rounded-full bg-fuchsia-400/10 blur-3xl" />
        <div className="absolute bottom-[-12%] left-1/3 h-80 w-80 rounded-full bg-blue-400/10 blur-3xl" />
      </div>

      <Header />

      <main className="relative mx-auto flex w-full max-w-7xl flex-col gap-6 px-4 py-6 sm:px-6 lg:px-8">
        <section className="glass-panel overflow-hidden rounded-[2rem] border-white/10 p-6 sm:p-8">
          <div className="grid gap-8 lg:grid-cols-[1.3fr_0.7fr] lg:items-center">
            <div className="space-y-5">
              <div className="inline-flex items-center gap-2 rounded-full border border-cyan-300/20 bg-cyan-300/10 px-3 py-1 text-xs font-semibold uppercase tracking-[0.3em] text-cyan-200">
                Premium AI Business Copilot
              </div>
              <div className="space-y-4">
                <h1 className="max-w-3xl text-4xl font-semibold tracking-tight text-white sm:text-5xl lg:text-6xl">
                  A polished command center for sales, insights, and document intelligence.
                </h1>
                <p className="max-w-2xl text-base leading-7 text-slate-300 sm:text-lg">
                  Upload files, query the data, and surface business answers through a single premium workspace built for clarity.
                </p>
              </div>
              <div className="flex flex-wrap gap-3">
                <a className="premium-button-primary" href="#chat">Ask a question</a>
                <a className="premium-button-secondary" href="#upload">Upload data</a>
              </div>
            </div>

            <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-1">
              <div className="rounded-3xl border border-white/10 bg-slate-950/50 p-5">
                <p className="text-xs uppercase tracking-[0.24em] text-slate-400">Live insight</p>
                <div className="mt-3 flex items-end justify-between gap-3">
                  <div>
                    <p className="text-3xl font-semibold text-white">Analytics</p>
                    <p className="mt-1 text-sm text-slate-400">Pandas routing for sales and transaction questions</p>
                  </div>
                  <div className="rounded-2xl bg-emerald-400/15 px-3 py-2 text-sm font-semibold text-emerald-300">Ready</div>
                </div>
              </div>
              <div className="rounded-3xl border border-white/10 bg-slate-950/50 p-5">
                <p className="text-xs uppercase tracking-[0.24em] text-slate-400">Connected sources</p>
                <p className="mt-3 text-3xl font-semibold text-white">CSV, PDF, DOCX, PPTX</p>
                <p className="mt-1 text-sm text-slate-400">Upload and index business files in one flow</p>
              </div>
            </div>
          </div>
        </section>

        <Dashboard />

        <section className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
          <Chat />
          <Upload />
        </section>
      </main>
    </div>
  )
}
