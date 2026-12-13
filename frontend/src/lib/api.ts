import { AnalyzeResponse } from "@/types/resume";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000/api";

export async function analyzeResume(
  file: File,
  jobDescription: string,
  consent: boolean
): Promise<AnalyzeResponse> {
  const formData = new FormData();
  formData.append("resume", file);
  formData.append("job_description", jobDescription);
  formData.append("consent", String(consent));

  // Do NOT set Content-Type manually; the browser sets multipart/form-data + boundary.
  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: "POST",
    body: formData,
  });

  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.error || "Failed to analyze resume.");
  }

  return data as AnalyzeResponse;
}
