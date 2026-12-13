"use client";

import { useState } from "react";
import UploadForm from "@/components/UploadForm";
import ResultsDashboard from "@/components/ResultsDashboard";
import { analyzeResume } from "@/lib/api";
import { AnalyzeResponse } from "@/types/resume";

export default function HomePage() {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AnalyzeResponse | null>(null);

  const handleAnalyze = async (
    file: File,
    jobDescription: string,
    consent: boolean
  ) => {
    setIsLoading(true);
    setError(null);
    try {
      const data = await analyzeResume(file, jobDescription, consent);
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "An unexpected error occurred.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-slate-50 px-4 py-10">
      <div className="mx-auto max-w-4xl space-y-8">
        <header className="text-center">
          <h1 className="text-3xl font-bold text-slate-900">AI Resume Analyzer</h1>
          <p className="mt-2 text-sm text-slate-600">
            Upload your PDF resume and compare it against a job description using
            deterministic skill matching and AI-powered feedback.
          </p>
        </header>

        <UploadForm onSubmit={handleAnalyze} isLoading={isLoading} />

        {error && (
          <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
            {error}
          </div>
        )}

        {result && <ResultsDashboard result={result} />}
      </div>
    </main>
  );
}
