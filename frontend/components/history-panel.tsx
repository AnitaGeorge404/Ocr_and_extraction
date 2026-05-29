"use client";

import { Search } from "lucide-react";

import { useDocuments } from "@/hooks/use-documents";
import { useAppStore } from "@/store/app-store";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

export function HistoryPanel() {
  const { search, setSearch, selectedDocumentId, setSelectedDocumentId } = useAppStore();
  const { data, isLoading } = useDocuments(search);

  return (
    <Card className="p-5">
      <div className="flex items-center gap-3">
        <Search className="h-4 w-4 text-slate-500" />
        <Input value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Search processed documents" />
      </div>
      <div className="mt-4 space-y-3">
        {isLoading ? <p className="text-sm text-slate-500">Loading history…</p> : null}
        {data?.items.map((item) => (
          <button
            className={`w-full rounded-2xl border p-4 text-left transition ${selectedDocumentId === item.id ? "border-primary bg-primary/10" : "border-border bg-card"}`}
            key={item.id}
            onClick={() => setSelectedDocumentId(item.id)}
            type="button"
          >
            <p className="font-medium">{item.filename}</p>
            <p className="mt-1 text-xs uppercase tracking-[0.2em] text-slate-500">{item.status}</p>
            <p className="mt-2 text-xs text-slate-500">{item.document_type ?? "Unknown document type"}</p>
          </button>
        ))}
      </div>
    </Card>
  );
}

