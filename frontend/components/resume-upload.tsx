"use client";

import { useState } from "react";
import { uploadResume } from "@/lib/api";

type ResumeUploadProps = {
  onUploaded: (fileName: string) => void;
};

export function ResumeUpload({ onUploaded }: ResumeUploadProps) {
  const [file, setFile] = useState<File | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  async function handleUpload() {
    if (!file) {
      setError("Please choose a PDF resume first.");
      return;
    }

    setIsUploading(true);
    setError(null);
    setSuccess(null);

    try {
      const result = await uploadResume(file);
      onUploaded(result.filename);
      setSuccess(`Uploaded ${result.filename} successfully.`);
    } catch {
      setError("Upload failed. Make sure the backend is running on port 8000.");
    } finally {
      setIsUploading(false);
    }
  }

  return (
    <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
      <div className="space-y-2">
        <p className="text-sm font-semibold uppercase tracking-[0.24em] text-atlas-200">Step 1</p>
        <h2 className="text-2xl font-semibold text-white">Upload Resume</h2>
        <p className="text-sm leading-6 text-slate-300">
          Start by sending a PDF resume to Atlas. We’ll keep the UI simple and focused.
        </p>
      </div>

      <div className="mt-6 space-y-4">
        <input
          type="file"
          accept=".pdf,application/pdf"
          onChange={(event) => setFile(event.target.files?.[0] ?? null)}
          className="block w-full cursor-pointer rounded-2xl border border-dashed border-white/15 bg-slate-950/40 px-4 py-3 text-sm text-slate-200 file:mr-4 file:rounded-xl file:border-0 file:bg-atlas-500 file:px-4 file:py-2 file:text-sm file:font-semibold file:text-white hover:border-atlas-300"
        />

        <button
          type="button"
          onClick={handleUpload}
          disabled={isUploading}
          className="inline-flex items-center justify-center rounded-2xl bg-atlas-500 px-5 py-3 text-sm font-semibold text-white transition hover:bg-atlas-400 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {isUploading ? "Uploading..." : "Upload Resume"}
        </button>

        {file ? (
          <p className="text-sm text-slate-300">
            Selected file: <span className="font-medium text-white">{file.name}</span>
          </p>
        ) : null}

        {error ? <p className="text-sm text-red-300">{error}</p> : null}
        {success ? <p className="text-sm text-emerald-300">{success}</p> : null}
      </div>
    </div>
  );
}