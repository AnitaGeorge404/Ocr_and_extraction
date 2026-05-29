export interface DocumentListItem {
  id: string;
  filename: string;
  status: string;
  document_type?: string | null;
  created_at: string;
  updated_at: string;
}

export interface DocumentListResponse {
  items: DocumentListItem[];
}

export interface DocumentResult {
  id: string;
  filename: string;
  status: string;
  document_type?: string | null;
  raw_text: string;
  data: Record<string, unknown>;
  confidence: Record<string, number>;
  pages: Array<Record<string, unknown>>;
  bounding_boxes: Array<Record<string, unknown>>;
  highlights: Record<string, unknown>;
}

export interface JobResponse {
  job_id: string;
  status: string;
  document_ids: string[];
}

