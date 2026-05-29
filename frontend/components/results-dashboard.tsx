"use client";

import { Download, FileJson2 } from "lucide-react";

import { useDocumentResult } from "@/hooks/use-documents";
import { useAppStore } from "@/store/app-store";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";

function downloadFile(name: string, content: string, type: string) {
  const blob = new Blob([content], { type });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = name;
  anchor.click();
  URL.revokeObjectURL(url);
}

export function ResultsDashboard() {
  const { selectedDocumentId } = useAppStore();
  const { data, isLoading } = useDocumentResult(selectedDocumentId);

  if (!selectedDocumentId) {
    return <Card className="p-8 text-sm text-slate-500">Select a processed document to view extracted results, OCR text, preview metadata, and export actions.</Card>;
  }

  if (isLoading || !data) {
    return <Card className="p-8 text-sm text-slate-500">Loading document result…</Card>;
  }

  return (
    <div className="space-y-6">
      <Card className="p-6">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-xs uppercase tracking-[0.25em] text-slate-500">Extraction summary</p>
            <h2 className="mt-2 text-2xl font-semibold">{data.filename}</h2>
          </div>
          <div className="flex gap-3">
            <Button
              variant="outline"
              onClick={() => downloadFile(`${data.id}.json`, JSON.stringify(data, null, 2), "application/json")}
              type="button"
            >
              <FileJson2 className="mr-2 h-4 w-4" />
              Export JSON
            </Button>
            <Button
              variant="outline"
              onClick={() => downloadFile(`${data.id}.csv`, Object.entries(data.confidence).map(([k, v]) => `${k},${v}`).join("\n"), "text/csv")}
              type="button"
            >
              <Download className="mr-2 h-4 w-4" />
              Export CSV
            </Button>
          </div>
        </div>
      </Card>

      <div className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
        <Card className="p-6">
          <h3 className="text-lg font-semibold">Extracted data</h3>
          <pre className="mt-4 overflow-auto rounded-2xl bg-slate-950 p-4 text-sm text-slate-100">{JSON.stringify(data.data, null, 2)}</pre>
        </Card>
        <Card className="p-6">
          <h3 className="text-lg font-semibold">Confidence</h3>
          <div className="mt-4 space-y-3">
            {Object.entries(data.confidence).map(([key, value]) => (
              <div className="flex items-center justify-between rounded-2xl bg-muted/60 px-4 py-3" key={key}>
                <span className="capitalize">{key}</span>
                <span className="font-semibold">{value}%</span>
              </div>
            ))}
          </div>
        </Card>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card className="p-6">
          <h3 className="text-lg font-semibold">Raw OCR text</h3>
          <pre className="mt-4 max-h-[22rem] overflow-auto whitespace-pre-wrap rounded-2xl bg-muted/70 p-4 text-sm">{data.raw_text || "No OCR text available yet."}</pre>
        </Card>
        <Card className="p-6">
          <h3 className="text-lg font-semibold">Preview and highlights</h3>
          <pre className="mt-4 max-h-[22rem] overflow-auto rounded-2xl bg-muted/70 p-4 text-sm">{JSON.stringify({ pages: data.pages, highlights: data.highlights }, null, 2)}</pre>
        </Card>
      </div>
    </div>
  );
}

