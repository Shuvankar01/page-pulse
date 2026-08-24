import { getGradeColor } from "../constants/thresholds";

/**
 * GradeGauge — displays the overall letter grade (A–F) as a prominent badge.
 */
export default function GradeGauge({ grade, score }) {
  const colorClass = getGradeColor(grade);

  return (
    <div className={`grade-gauge ${colorClass}`} aria-label={`Overall grade: ${grade}`}>
      <span className="grade-letter">{grade}</span>
      <span className="grade-score">{score}/100</span>
    </div>
  );
}
