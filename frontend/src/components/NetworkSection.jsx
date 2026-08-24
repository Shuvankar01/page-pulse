/**
 * NetworkSection — redirect chain, CDN detection, server technology, IP.
 */
export default function NetworkSection({ network, report }) {
  if (!network) return <p className="section-empty-note">Network data unavailable.</p>;

  const chain = network.redirect_chain || [];
  const tech = network.server_technology || {};

  return (
    <div className="section-content">
      <div className="section-group">
        <h3 className="section-group-title">Connection Info</h3>
        <div className="section-group-body">
          <div className="detail-row">
            <span className="detail-label">IP Address</span>
            <span className="detail-value">{network.ip_address ?? <span className="text-muted">—</span>}</span>
          </div>
          <div className="detail-row">
            <span className="detail-label">CDN</span>
            <span className="detail-value">
              {network.cdn_detected
                ? <span className="badge badge-success">{network.cdn_detected}</span>
                : <span className="text-muted">Not detected</span>}
            </span>
          </div>
          {Object.entries(tech).map(([key, label]) => (
            <div key={key} className="detail-row">
              <span className="detail-label">{key === "server" ? "Server" : "Powered By"}</span>
              <span className="detail-value"><span className="badge badge-neutral">{label}</span></span>
            </div>
          ))}
        </div>
      </div>

      {chain.length > 0 && (
        <div className="section-group">
          <h3 className="section-group-title">Redirect Chain ({chain.length} hops)</h3>
          <div className="section-group-body redirect-chain">
            {chain.map((url, i) => (
              <div key={i} className="redirect-step">
                <span className="redirect-index">{i + 1}</span>
                <span className="redirect-url">{url}</span>
                {i < chain.length - 1 && <span className="redirect-arrow">→</span>}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
