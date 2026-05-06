import React, { useState } from 'react'
import api from '../services/api'

export default function Chat() {
  const [input, setInput] = useState('')
  const [messages, setMessages] = useState([])

  const quickPrompts = [
    'What is total revenue?',
    'Show top customers',
    'What is transaction 629?',
  ]

  async function send() {
    if (!input) return
    const userMsg = { role: 'user', text: input }
    setMessages((m) => [...m, userMsg])
    setInput('')
    try {
      const res = await api.post('/chat', { query: input })
      setMessages((m) => [...m, { role: 'assistant', text: res.data.answer || 'No answer' }])
    } catch (e) {
      setMessages((m) => [...m, { role: 'assistant', text: 'Error contacting server' }])
    }
  }

  return (
    <section id="chat" className="glass-panel flex min-h-[640px] flex-col rounded-[2rem] p-6">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.28em] text-cyan-200/70">Conversation</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">AI Chat</h2>
          <p className="mt-2 max-w-xl text-sm leading-6 text-slate-400">Ask for revenue summaries, exact transaction lookups, or document context in one place.</p>
        </div>
        <div className="rounded-full border border-white/10 bg-white/5 px-3 py-1 text-xs font-semibold text-slate-300">
          Live assistant
        </div>
      </div>

      <div className="mt-5 flex flex-wrap gap-2">
        {quickPrompts.map((prompt) => (
          <button
            key={prompt}
            type="button"
            onClick={() => setInput(prompt)}
            className="rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs font-medium text-slate-200 transition hover:bg-white/10"
          >
            {prompt}
          </button>
        ))}
      </div>

      <div className="mt-6 flex-1 space-y-3 overflow-auto pr-1">
        {messages.map((m, i) => (
          <div key={i} className={m.role === 'user' ? 'flex justify-end' : 'flex justify-start'}>
            <div
              className={
                m.role === 'user'
                  ? 'max-w-[80%] rounded-3xl rounded-br-md bg-gradient-to-r from-cyan-300 to-blue-400 px-4 py-3 text-sm font-medium text-slate-950 shadow-lg shadow-cyan-500/20'
                  : 'max-w-[80%] rounded-3xl rounded-bl-md border border-white/10 bg-slate-950/60 px-4 py-3 text-sm leading-6 text-slate-200'
              }
            >
              {m.text}
            </div>
          </div>
        ))}
        {messages.length === 0 && (
          <div className="rounded-[1.5rem] border border-dashed border-white/10 bg-white/5 p-6 text-sm leading-6 text-slate-400">
            Start with a question about revenue, customers, or a specific transaction. The response will appear here in a clean conversation format.
          </div>
        )}
      </div>

      <div className="mt-6 rounded-[1.5rem] border border-white/10 bg-slate-950/40 p-3">
        <div className="flex gap-3">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && send()}
            className="premium-input flex-1"
            placeholder="Ask a business question..."
          />
          <button onClick={send} className="premium-button-primary shrink-0">
            Send
          </button>
        </div>
      </div>
    </section>
  )
}
