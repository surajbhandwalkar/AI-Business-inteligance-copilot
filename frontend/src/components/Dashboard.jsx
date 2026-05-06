import React from 'react'

export default function Dashboard() {
  const metrics = [
    { label: 'Revenue tracked', value: '$456K', note: 'Current retail dataset total' },
    { label: 'Documents indexed', value: '1,000', note: 'Rows and files available for search' },
    { label: 'AI routes', value: '2 layers', note: 'Analytics + retrieval handling' },
    { label: 'Latency target', value: '< 3s', note: 'Fast answers for business queries' },
  ]

  return (
    <section id="dashboard" className="space-y-4">
      <div className="flex items-end justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.28em] text-cyan-200/70">Command center</p>
          <h2 className="mt-2 text-2xl font-semibold text-white sm:text-3xl">Business overview</h2>
        </div>
        <div className="hidden rounded-full border border-emerald-400/20 bg-emerald-400/10 px-3 py-1 text-xs font-semibold text-emerald-300 sm:inline-flex">
          Live and ready
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {metrics.map((metric) => (
          <article key={metric.label} className="glass-panel rounded-[1.75rem] p-5">
            <p className="text-sm text-slate-400">{metric.label}</p>
            <p className="mt-3 text-3xl font-semibold text-white">{metric.value}</p>
            <p className="mt-2 text-sm leading-6 text-slate-400">{metric.note}</p>
          </article>
        ))}
      </div>

      <div className="grid gap-4 lg:grid-cols-[1.15fr_0.85fr]">
        <article className="glass-panel rounded-[1.75rem] p-6">
          <div className="flex items-center justify-between gap-4">
            <div>
              <p className="text-sm text-slate-400">Insight stream</p>
              <h3 className="mt-1 text-xl font-semibold text-white">What the copilot can answer now</h3>
            </div>
            <div className="rounded-full border border-cyan-300/20 bg-cyan-300/10 px-3 py-1 text-xs font-semibold text-cyan-200">
              AI + BI
            </div>
          </div>

          <div className="mt-6 grid gap-4 sm:grid-cols-3">
            {[
              ['Revenue', 'Totals, trends, top customers'],
              ['Lookup', 'Exact transactions and row-level facts'],
              ['Docs', 'Search uploaded PDFs, DOCX, PPTX'],
            ].map(([title, description]) => (
              <div key={title} className="rounded-3xl border border-white/10 bg-slate-950/40 p-4">
                <p className="text-sm font-semibold text-white">{title}</p>
                <p className="mt-2 text-sm leading-6 text-slate-400">{description}</p>
              </div>
            ))}
          </div>
        </article>

        <article className="glass-panel rounded-[1.75rem] p-6">
          <p className="text-sm text-slate-400">Workflow</p>
          <h3 className="mt-1 text-xl font-semibold text-white">Premium experience checklist</h3>
          <div className="mt-5 space-y-4">
            {[
              'Upload your sales file or business document',
              'Ask the assistant for summary, trends, or exact lookup',
              'Read the structured result directly in the UI',
            ].map((item, index) => (
              <div key={item} className="flex items-start gap-3 rounded-2xl border border-white/10 bg-white/5 p-4">
                <div className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-cyan-300 to-blue-400 text-sm font-bold text-slate-950">
                  {index + 1}
                </div>
                <p className="text-sm leading-6 text-slate-300">{item}</p>
              </div>
            ))}
          </div>
        </article>
      </div>
    </section>
  )
}
