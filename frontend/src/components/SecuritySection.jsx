/**
 * SecuritySection — security header checklist and HTTPS status.
 */
export default function SecuritySection({ security }) {
  if (!security) return <p className="section-empty-note">Security data unavailable.</p>;

  const headers = security.headers || {};
  const allHeaders = Object.entries(headers);

  return (
    <div className="section-content">
      <div className="section-group">
        <h3 className="section-group-title">HTTPS & Connection</h3>
        <div className="section-group-body">
          <div className="detail-row">
            <span className="detail-label">HTTPS</span>
            <span className="detail-value">
              <span className={`badge ${security.https ? "badge-success" : "badge-error"}`}>
                {security.https ? "Enabled" : "Not enabled"}
              </span>
            </span>
          </div>
          {security.server_header && (
            <div className="detail-row">
              <span className="detail-label">Server</span>
              <span className="detail-value">{security.server_header}</span>
            </div>
          )}
          {security.x_powered_by && (
            <div className="detail-row">
              <span className="detail-label">X-Powered-By</span>
              <span className="detail-value">{security.x_powered_by}</span>
            </div>
          )}
        </div>
      </div>

      <div className="section-group">
        <h3 className="section-group-title">Security Headers</h3>
        <div className="section-group-body security-header-list">
          {allHeaders.map(([key, data]) => (
            <div key={key} className="security-header-row">
              <span className={`security-dot ${data.present ? "dot-success" : "dot-error"}`} />
              <span className="security-header-label">{data.label}</span>
              <span className={`badge ${data.present ? "badge-success" : "badge-error"}`}>
                {data.present ? "Present" : "Missing"}
              </span>
              {data.present && data.value && (
                <span className="security-header-value">{data.value}</span>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
