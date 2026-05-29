import { create } from "zustand";

interface AppState {
  selectedDocumentId: string | null;
  search: string;
  setSelectedDocumentId: (id: string | null) => void;
  setSearch: (search: string) => void;
}

export const useAppStore = create<AppState>((set) => ({
  selectedDocumentId: null,
  search: "",
  setSelectedDocumentId: (selectedDocumentId) => set({ selectedDocumentId }),
  setSearch: (search) => set({ search }),
}));

