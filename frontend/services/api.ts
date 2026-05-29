import { DocumentListResponse, DocumentResult, JobResponse } from "@/types/document";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export async function processDocuments(files: File[]) {
  const formData = new FormData();
  files.forEach((file) => formData.append("files", file));
  const response = await fetch(`${API_BASE}/api/documents/process`, {
    method: "POST",
    body: formData,
  });
  if (!response.ok) {
    throw new Error("Failed to process documents");
  }
  return (await response.json()) as JobResponse;
}

export async function fetchDocuments(search?: string) {
  const query = search ? `?search=${encodeURIComponent(search)}` : "";
  const response = await fetch(`${API_BASE}/api/documents${query}`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Failed to fetch documents");
  }
  return (await response.json()) as DocumentListResponse;
}

export async function fetchDocumentResult(id: string) {
  const response = await fetch(`${API_BASE}/api/documents/${id}/result`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Failed to fetch document result");
  }
  return (await response.json()) as DocumentResult;
}

