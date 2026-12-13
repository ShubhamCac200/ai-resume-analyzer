"use client";

import React, { useState } from "react";

interface UploadFormProps {
  onSubmit: (file: File, jobDescription: string, consent: boolean) => Promise<void>;
  isLoading: boolean;
}

export default function UploadForm({ onSubmit, isLoading }: UploadFormProps) {
  const [file, setFile] = useState<File | null>(null);
  const [jobDescription, setJobDescription] = useState("");
  const [consent, setConsent] = useState(false);
  const [localError, setLocalError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLocalError(null);

    if (!file) {
      setLocalError("Please select a PDF resume file.");
      return;
    }
    if (!jobDescription.trim()) {
      setLocalError("Please paste a job description.");
      return;
    }
    if (!consent) {
      setLocalError("Please confirm consent before sending resume data to the AI service.");
      return;
    }

    await onSubmit(file, jobDescription, consent);
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="space-y-5 rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
    >
      <div>
        <label className="block text-sm font-medium text-slate-700">
          Upload Resume (PDF, max 5 MB)
        </label>
        <input
          type="file"
          accept=".pdf,application/pdf"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="mt-2 block w-full text-sm text-slate-600 file:mr-4 file:rounded-lg file:border-0 file:bg-indigo-50 file:px-4 file:py-2 file:text-sm file:font-semibold file:text-indigo-700 hover:file:bg-indigo-100"
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-slate-700">
          Job Description
        </label>
        <textarea
          rows={6}
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
          placeholder="Paste the job description (Required Skills, Preferred Skills, Qualifications)..."
          className="mt-2 w-full rounded-lg border border-slate-300 p-3 text-sm text-slate-800 focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500"
        />
      </div>

      <label className="flex items-start gap-2 text-xs text-slate-600">
        <input
          type="checkbox"
          checked={consent}
          onChange={(e) => setConsent(e.target.checked)}
          className="mt-0.5 h-4 w-4 rounded border-slate-300 text-indigo-600"
        />
        <span>
          I consent to sending extracted resume text (excluding permanent storage) to an
          external OpenAI-compatible AI service for generating improvement suggestions.
        </span>
      </label>

      {localError && (
        <p className="rounded-lg bg-red-50 px-3 py-2 text-sm text-red-700">
          {localError}
        </p>
      )}

      <button
        type="submit"
        disabled={isLoading}
        className="w-full rounded-lg bg-indigo-600 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-60"
      >
        {isLoading ? "Analyzing Resume..." : "Analyze Resume"}
      </button>
    </form>
  );
}
