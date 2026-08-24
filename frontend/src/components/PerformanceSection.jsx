/**
 * PerformanceSection — page size, compression, caching, and load estimate.
 */
export default function PerformanceSection({ performance, responseTimeMs }) {
  if (!performance) return <p className="section-empty-note">Performance data unavailable.</p>;

  return (
    <div className="section-content">
      <div className="section-group">
        <h3 className="section-group-title">Page Weight</h3>
        <div className="section-group-body">
          <div className="detail-row">
            <span className="detail-label">Page Size</span>
            <span className="detail-value">
              <SizeBadge kb={performance.page_size_kb} />
            </span>
          </div>
          <div className="detail-row">
            <span className="detail-label">Compression</span>
            <span className="detail-value">
              <span className={`badge ${performance.compression_enabled ? "badge-success" : "badge-warning"}`}>
                {performance.compression_enabled
                  ? (performance.content_encoding || "Enabled")
                  : "Disabled"}
              </span>
            </span>
          </div>
          <div className="detail-row">
            <span className="detail-label">Estimated Load</span>
            <span className="detail-value">{performance.estimated_load_seconds}s</span>
          </div>
        </div>
      </div>

      <div className="section-group">
        <h3 className="section-group-title">Caching</h3>
        <div className="section-group-body">
          <div className="detail-row">
            <span className="detail-label">Cache-Control</span>
            <span className="detail-value">
              {performance.cache_control
                ? <code className="inline-code">{performance.cache_control}</code>
                : <span className="badge badge-warning">Not set</span>}
            </span>
          </div>
          <div className="detail-row">
            <span className="detail-label">ETag</span>
            <span className="detail-value">
              {performance.etag
                ? <span className="badge badge-success">Present</span>
                : <span className="badge badge-neutral">Absent</span>}
            </span>
          </div>
          <div className="detail-row">
            <span className="detail-label">Last-Modified</span>
            <span className="detail-value">
              {performance.last_modified || <span className="text-muted">—</span>}
            </span>
          </div>
        </div>
      </div>

      <div className="section-group">
        <h3 className="section-group-title">Server Response</h3>
        <div className="section-group-body">
          <div className="detail-row">
            <span className="detail-label">Response Time</span>
            <span className="detail-value">
              <ResponseTimeBadge ms={responseTimeMs} />
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}

function SizeBadge({ kb }) {
  const variant = kb > 2000 ? "badge-error" : kb > 500 ? "badge-warning" : "badge-success";
  return <span className={`badge ${variant}`}>{kb} KB</span>;
}

function ResponseTimeBadge({ ms }) {
  const variant = ms < 800 ? "badge-success" : ms < 2000 ? "badge-warning" : "badge-error";
  return <span className={`badge ${variant}`}>{ms} ms</span>;
}
