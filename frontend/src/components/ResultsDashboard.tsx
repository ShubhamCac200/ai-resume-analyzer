"use client";

import { AnalyzeResponse } from "@/types/resume";

interface ResultsDashboardProps {
  result: AnalyzeResponse;
}

export default function ResultsDashboard({ result }: ResultsDashboardProps) {
  const { resume_data, match_result, ai_suggestions } = result;

  return (
    <div className="space-y-6">
      {/* Score Card */}
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-lg font-semibold text-slate-900">
              Deterministic Match Score
            </h2>
            <p className="text-xs text-slate-500">
              Calculated in Python: Required ({match_result.score_breakdown.required_match_rate}%)
              × {match_result.score_breakdown.required_weight} + Preferred (
              {match_result.score_breakdown.preferred_match_rate}%) ×{" "}
              {match_result.score_breakdown.preferred_weight}
            </p>
          </div>
          <span className="text-4xl font-bold text-indigo-600">
            {match_result.score}%
          </span>
        </div>
      </div>

      {/* Candidate Info */}
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <h3 className="text-base font-semibold text-slate-900">Candidate Information</h3>
        <div className="mt-3 grid grid-cols-1 gap-2 text-sm text-slate-700 sm:grid-cols-3">
          <div><span className="font-medium">Name:</span> {resume_data.name || "N/A"}</div>
          <div><span className="font-medium">Email:</span> {resume_data.email || "N/A"}</div>
          <div><span className="font-medium">Phone:</span> {resume_data.phone || "N/A"}</div>
        </div>
        <div className="mt-4">
          <span className="text-xs font-medium uppercase text-slate-500">Extracted Skills</span>
          <div className="mt-2 flex flex-wrap gap-2">
            {resume_data.skills.map((skill) => (
              <span
                key={skill}
                className="rounded-full bg-slate-100 px-3 py-1 text-xs font-medium text-slate-700"
              >
                {skill}
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* Skills Breakdown */}
      <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
        <div className="rounded-xl border border-emerald-200 bg-emerald-50/50 p-4">
          <h4 className="text-sm font-semibold text-emerald-800">Matched Skills</h4>
          <ul className="mt-2 list-disc pl-4 text-sm text-emerald-700">
            {match_result.matched_skills.length > 0 ? (
              match_result.matched_skills.map((s) => <li key={s}>{s}</li>)
            ) : (
              <li>None</li>
            )}
          </ul>
        </div>
        <div className="rounded-xl border border-amber-200 bg-amber-50/50 p-4">
          <h4 className="text-sm font-semibold text-amber-800">Partially Matched</h4>
          <ul className="mt-2 list-disc pl-4 text-sm text-amber-700">
            {match_result.partial_skills.length > 0 ? (
              match_result.partial_skills.map((s) => <li key={s}>{s}</li>)
            ) : (
              <li>None</li>
            )}
          </ul>
        </div>
        <div className="rounded-xl border border-rose-200 bg-rose-50/50 p-4">
          <h4 className="text-sm font-semibold text-rose-800">Missing Skills</h4>
          <ul className="mt-2 list-disc pl-4 text-sm text-rose-700">
            {match_result.missing_skills.length > 0 ? (
              match_result.missing_skills.map((s) => <li key={s}>{s}</li>)
            ) : (
              <li>None</li>
            )}
          </ul>
        </div>
      </div>

      {/* AI Suggestions */}
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm space-y-4">
        <h3 className="text-base font-semibold text-slate-900">AI Improvement Suggestions</h3>
        <p className="text-sm text-slate-700">{ai_suggestions.overall_review}</p>

        <div>
          <h4 className="text-sm font-medium text-slate-800">Weak Sections</h4>
          <ul className="mt-1 list-disc pl-5 text-sm text-slate-600">
            {ai_suggestions.weak_sections.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>

        <div>
          <h4 className="text-sm font-medium text-slate-800">Skills to Highlight</h4>
          <ul className="mt-1 list-disc pl-5 text-sm text-slate-600">
            {ai_suggestions.skills_to_highlight.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>

        <div>
          <h4 className="text-sm font-medium text-slate-800">Project Improvements</h4>
          <ul className="mt-1 list-disc pl-5 text-sm text-slate-600">
            {ai_suggestions.project_improvements.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}
