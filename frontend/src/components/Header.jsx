import React from 'react'

export default function Header() {
  return (
    <header className="sticky top-0 z-20 border-b border-white/10 bg-slate-950/70 backdrop-blur-xl">
      <div className="mx-auto flex w-full max-w-7xl items-center justify-between gap-4 px-4 py-4 sm:px-6 lg:px-8">
        <a href="#top" className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-gradient-to-br from-cyan-300 to-blue-500 text-base font-bold text-slate-950 shadow-lg shadow-cyan-500/20">
            AI
          </div>
          <div>
            <p className="text-sm uppercase tracking-[0.3em] text-cyan-200/80">Business Intelligence</p>
            <h1 className="text-lg font-semibold text-white">Copilot Studio</h1>
          </div>
        </a>

        <nav className="flex items-center gap-2 text-sm">
          <a className="rounded-full px-4 py-2 text-slate-300 transition hover:bg-white/5 hover:text-white" href="#dashboard">Dashboard</a>
          <a className="rounded-full px-4 py-2 text-slate-300 transition hover:bg-white/5 hover:text-white" href="#chat">Chat</a>
          <a className="rounded-full px-4 py-2 text-slate-300 transition hover:bg-white/5 hover:text-white" href="#upload">Upload</a>
        </nav>
      </div>
    </header>
  )
}
