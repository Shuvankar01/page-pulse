/**
 * Score and badge thresholds for the UI.
 * Single source of truth — no magic numbers scattered across components.
 */

/** HTTP status → badge variant */
export function getStatusVariant(status) {
  if (status >= 200 && status < 300) return "success";
  if (status >= 300 && status < 400) return "warning";
  return "error";
}

/** Response time (ms) → badge variant */
export function getResponseTimeVariant(ms) {
  if (ms < 800) return "success";
  if (ms < 2000) return "warning";
  return "error";
}

/** Overall score (0-100) → badge variant */
export function getScoreVariant(score) {
  if (score >= 70) return "success";
  if (score >= 45) return "warning";
  return "error";
}

/** Letter grade → CSS color class */
export function getGradeColor(grade) {
  const map = { A: "grade-a", B: "grade-b", C: "grade-c", D: "grade-d", F: "grade-f" };
  return map[grade] || "grade-f";
}
