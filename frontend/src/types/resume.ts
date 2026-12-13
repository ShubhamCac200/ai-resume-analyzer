export interface ResumeData {
  name: string | null;
  email: string | null;
  phone: string | null;
  skills: string[];
  education: string[];
  experience: string[];
  projects: string[];
}

export interface JobDescriptionData {
  required_skills: string[];
  preferred_skills: string[];
  qualifications: string[];
}

export interface MatchResult {
  score: number;
  matched_skills: string[];
  partial_skills: string[];
  missing_skills: string[];
  score_breakdown: {
    required_weight: number;
    preferred_weight: number;
    required_match_rate: number;
    preferred_match_rate: number;
    formula: string;
  };
}

export interface AISuggestions {
  weak_sections: string[];
  skills_to_highlight: string[];
  project_improvements: string[];
  overall_review: string;
}

export interface AnalyzeResponse {
  filename: string;
  page_count: number;
  resume_data: ResumeData;
  job_data: JobDescriptionData;
  match_result: MatchResult;
  ai_suggestions: AISuggestions;
}
