"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { fetchDocumentResult, fetchDocuments, processDocuments } from "@/services/api";

export function useDocuments(search: string) {
  return useQuery({
    queryKey: ["documents", search],
    queryFn: () => fetchDocuments(search),
  });
}

export function useDocumentResult(id: string | null) {
  return useQuery({
    queryKey: ["document-result", id],
    queryFn: () => fetchDocumentResult(id as string),
    enabled: Boolean(id),
  });
}

export function useProcessDocuments() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: processDocuments,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["documents"] });
    },
  });
}
