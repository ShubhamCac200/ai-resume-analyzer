# Matching Algorithm

`matcher_service.py` computes an explainable `0–100` score in Python:

1. **Normalization**: Lowercases skills and maps aliases (`js` → `javascript`, `postgres` → `postgresql`).
2. **Scoring per JD Skill**:
   - Exact normalized match: `1.0` (`matched_skills`)
   - Related skill family (e.g., `React` ↔ `Next.js`): `0.5` (`partial_skills`)
   - Not found: `0.0` (`missing_skills`)
3. **Weighted Formula**:
   - Required skills weight = `0.7`, Preferred skills weight = `0.3` (or `1.0` if preferred is empty).
   - `score = round((required_rate * req_weight + preferred_rate * pref_weight) * 100, 1)`

## Limitations
Keyword matching does not measure years of experience or project depth; qualitative feedback is handled separately by `ai_service.py`.
