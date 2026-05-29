import { HistoryPanel } from "@/components/history-panel";
import { ResultsDashboard } from "@/components/results-dashboard";
import { ThemeToggle } from "@/components/theme-toggle";
import { UploadZone } from "@/components/upload-zone";

export default function HomePage() {
  return (
    <main className="min-h-screen px-4 py-8 md:px-8">
      <section className="mx-auto max-w-7xl">
        <div className="mb-8 flex flex-col justify-between gap-6 rounded-[2rem] border border-border bg-card/75 p-8 backdrop-blur lg:flex-row lg:items-center">
          <div className="max-w-3xl">
            <p className="text-xs uppercase tracking-[0.3em] text-slate-500">Intelligent document operations</p>
            <h1 className="mt-3 text-4xl font-semibold tracking-tight md:text-6xl">Extract trusted insights from messy documents at SaaS speed.</h1>
            <p className="mt-4 max-w-2xl text-base text-slate-600 dark:text-slate-300">
              Upload PDFs or images, run OCR with layout-aware extraction, inspect field confidence, and manage processing history from one polished control plane.
            </p>
          </div>
          <ThemeToggle />
        </div>

        <div className="grid gap-6 xl:grid-cols-[0.85fr_1.15fr]">
          <div className="space-y-6">
            <UploadZone />
            <HistoryPanel />
          </div>
          <ResultsDashboard />
        </div>
      </section>
    </main>
  );
}

