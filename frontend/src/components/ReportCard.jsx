import React from "react";

function ReportCard({ report }) {
  const getStatusBadge = (status) => {
    if (status >= 200 && status < 300) return "badge-success";
    if (status >= 300 && status < 400) return "badge-warning";
    return "badge-error";
  };

  const getResponseTimeBadge = (time) => {
    if (time < 500) return "badge-success";
    if (time < 1500) return "badge-warning";
    return "badge-error";
  };

  return (
    <div className="card glass-effect fade-in">
      <div className="card-header">
        <h2>Audit Results</h2>
        <a href={report.url} target="_blank" rel="noreferrer" className="link-external">
          {report.url}
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className="icon-small">
            <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
            <polyline points="15 3 21 3 21 9"></polyline>
            <line x1="10" y1="14" x2="21" y2="3"></line>
          </svg>
        </a>
      </div>

      <div className="grid-stats">
        <div className="stat-item">
          <span className="stat-label">HTTP Status</span>
          <div className="stat-value">
            <span className={`badge ${getStatusBadge(report.status)}`}>{report.status}</span>
          </div>
        </div>
        <div className="stat-item">
          <span className="stat-label">Response Time</span>
          <div className="stat-value">
            <span className={`badge ${getResponseTimeBadge(report.response_time_ms)}`}>
              {report.response_time_ms} ms
            </span>
          </div>
        </div>
        <div className="stat-item">
          <span className="stat-label">Word Count</span>
          <div className="stat-value">{report.word_count.toLocaleString()}</div>
        </div>
        <div className="stat-item">
          <span className="stat-label">H1 Count</span>
          <div className="stat-value">{report.h1_count}</div>
        </div>
        <div className="stat-item">
          <span className="stat-label">Missing ALT Tags</span>
          <div className="stat-value">
            {report.images_missing_alt > 0 ? (
              <span className="badge badge-warning">{report.images_missing_alt}</span>
            ) : (
              <span className="badge badge-success">Perfect</span>
            )}
          </div>
        </div>
        <div className="stat-item">
          <span className="stat-label">Redirects</span>
          <div className="stat-value">
            {report.redirect_count > 0 ? (
              <span className="badge badge-warning">{report.redirect_count}</span>
            ) : (
              <span className="badge badge-success">None</span>
            )}
          </div>
        </div>
      </div>

      <div className="report-details">
        <div className="detail-row">
          <span className="detail-label">Page Title</span>
          <span className="detail-value">{report.title || <span className="text-muted">No title found</span>}</span>
        </div>
        <div className="detail-row">
          <span className="detail-label">Meta Description</span>
          <span className="detail-value">{report.meta_description || <span className="text-muted">No meta description found</span>}</span>
        </div>
        {report.final_url && report.final_url !== report.url && (
          <div className="detail-row">
            <span className="detail-label">Final URL</span>
            <span className="detail-value">{report.final_url}</span>
          </div>
        )}
        {report.content_type && (
          <div className="detail-row">
            <span className="detail-label">Content Type</span>
            <span className="detail-value">{report.content_type}</span>
          </div>
        )}
      </div>
    </div>
  );
}

export default ReportCard;
