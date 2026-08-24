import { getScoreVariant } from "../constants/thresholds";

/**
 * ScoreCard — displays a row of four category scores as circular gauges.
 */
export default function ScoreCard({ scores }) {
  if (!scores) return null;

  const categories = [
    { label: "SEO",           score: scores.seo_score },
    { label: "Security",      score: scores.security_score },
    { label: "Accessibility", score: scores.accessibility_score },
    { label: "Performance",   score: scores.performance_score },
  ];

  return (
    <div className="score-card">
      {categories.map(({ label, score }) => (
        <ScoreGauge key={label} label={label} score={score} />
      ))}
    </div>
  );
}

function ScoreGauge({ label, score }) {
  const variant = getScoreVariant(score);
  // SVG circle gauge: circumference = 2π × r = 2 × 3.14159 × 26 ≈ 163.4
  const circumference = 163.4;
  const offset = circumference - (score / 100) * circumference;

  return (
    <div className={`score-gauge score-gauge--${variant}`} aria-label={`${label} score: ${score}`}>
      <svg viewBox="0 0 60 60" className="gauge-svg">
        {/* Background ring */}
        <circle cx="30" cy="30" r="26" className="gauge-bg" />
        {/* Progress ring */}
        <circle
          cx="30"
          cy="30"
          r="26"
          className="gauge-fill"
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          transform="rotate(-90 30 30)"
        />
        {/* Score text */}
        <text x="30" y="34" className="gauge-text">{score}</text>
      </svg>
      <span className="gauge-label">{label}</span>
    </div>
  );
}
