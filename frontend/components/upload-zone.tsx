"use client";

import { useMemo, useState } from "react";
import { useDropzone } from "react-dropzone";
import { FileUp, LoaderCircle } from "lucide-react";

import { useProcessDocuments } from "@/hooks/use-documents";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";

const ACCEPTED_TYPES = {
  "application/pdf": [".pdf"],
  "image/png": [".png"],
  "image/jpeg": [".jpg", ".jpeg"],
};

export function UploadZone() {
  const mutation = useProcessDocuments();
  const [files, setFiles] = useState<File[]>([]);

  const { getRootProps, getInputProps } = useDropzone({
    accept: ACCEPTED_TYPES,
    maxSize: 10 * 1024 * 1024,
    onDrop: (acceptedFiles) => setFiles(acceptedFiles),
  });

  const progress = useMemo(() => {
    if (mutation.isPending) return 72;
    if (mutation.isSuccess) return 100;
    return files.length > 0 ? 24 : 0;
  }, [files.length, mutation.isPending, mutation.isSuccess]);

  return (
    <Card className="p-6">
      <div {...getRootProps()} className="cursor-pointer rounded-[1.5rem] border border-dashed border-border p-8 text-center">
        <input {...getInputProps()} />
        <FileUp className="mx-auto mb-4 h-10 w-10 text-primary" />
        <h2 className="text-xl font-semibold">Drop documents here</h2>
        <p className="mt-2 text-sm text-slate-500">PDF, PNG, JPG, JPEG up to 10MB each. Batch upload supported.</p>
      </div>
      <div className="mt-5 space-y-3">
        {files.map((file) => (
          <div key={file.name} className="flex items-center justify-between rounded-2xl bg-muted/60 px-4 py-3 text-sm">
            <span>{file.name}</span>
            <span>{(file.size / 1024 / 1024).toFixed(2)} MB</span>
          </div>
        ))}
      </div>
      <div className="mt-5">
        <Progress value={progress} />
      </div>
      <div className="mt-5 flex justify-end">
        <Button onClick={() => mutation.mutate(files)} disabled={files.length === 0 || mutation.isPending}>
          {mutation.isPending ? <LoaderCircle className="mr-2 h-4 w-4 animate-spin" /> : null}
          Process documents
        </Button>
      </div>
    </Card>
  );
}

