import { DocumentListResponse, DocumentResult, JobResponse } from "@/types/document";

function getApiBase() {
  const configured = process.env.NEXT_PUBLIC_API_BASE_URL?.trim();
  if (configured) {
    return configured.replace(/\/$/, "");
  }

  if (typeof window !== "undefined" && window.location.hostname === "localhost") {
    return "http://localhost:8000";
  }

  throw new Error("Missing NEXT_PUBLIC_API_BASE_URL for this deployment.");
}

export async function processDocuments(files: File[]) {
  const apiBase = getApiBase();
  const formData = new FormData();
  files.forEach((file) => formData.append("files", file));
  const response = await fetch(`${apiBase}/api/documents/process`, {
    method: "POST",
    body: formData,
  });
  if (!response.ok) {
    throw new Error("Failed to process documents");
  }
  return (await response.json()) as JobResponse;
}

export async function fetchDocuments(search?: string) {
  const apiBase = getApiBase();
  const query = search ? `?search=${encodeURIComponent(search)}` : "";
  const response = await fetch(`${apiBase}/api/documents${query}`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Failed to fetch documents");
  }
  return (await response.json()) as DocumentListResponse;
}

export async function fetchDocumentResult(id: string) {
  const apiBase = getApiBase();
  const response = await fetch(`${apiBase}/api/documents/${id}/result`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Failed to fetch document result");
  }
  return (await response.json()) as DocumentResult;
}
