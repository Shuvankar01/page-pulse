import { getGradeColor } from "../constants/thresholds";

/**
 * HistoryList — recent audit history from localStorage.
 * Shows URL, HTTP status dot, response time, grade badge, and relative timestamp.
 */
export default function HistoryList({ history, onSelect, onClear }) {
  if (!history || history.length === 0) return null;

  return (
    <div className="history-section">
      <div className="history-header">
        <h3>Recent Audits</h3>
        <button onClick={onClear} className="btn-ghost" aria-label="Clear history">
          Clear all
        </button>
      </div>
      <div className="history-list">
        {history.map((item, index) => (
          <button
            key={index}
            className="history-item"
            onClick={() => onSelect(item.url)}
            aria-label={`Re-audit ${item.url}`}
          >
            <span
              className={`status-dot ${item.status >= 200 && item.status < 300 ? "dot-success" : "dot-error"}`}
              aria-hidden="true"
            />
            <span className="history-url">{item.url}</span>
            <span className="history-time">{item.response_time_ms}ms</span>
            {item.overall_grade && (
              <span className={`history-grade ${getGradeColor(item.overall_grade)}`}>
                {item.overall_grade}
              </span>
            )}
          </button>
        ))}
      </div>
    </div>
  );
}
