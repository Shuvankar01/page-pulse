/**
 * AssetsSection — images, links, CSS/JS counts, and page resource metadata.
 */
export default function AssetsSection({ assets }) {
  if (!assets) return <p className="section-empty-note">Asset data unavailable.</p>;

  const images = assets.images || {};
  const links = assets.links || {};

  return (
    <div className="section-content">
      <div className="section-group">
        <h3 className="section-group-title">Images</h3>
        <div className="section-group-body">
          <StatRow label="Total Images"    value={images.total ?? 0} />
          <StatRow label="Missing ALT"     value={images.missing_alt ?? 0} bad={images.missing_alt > 0} />
          <StatRow label="External Images" value={images.external ?? 0} />
        </div>
      </div>

      <div className="section-group">
        <h3 className="section-group-title">Links</h3>
        <div className="section-group-body">
          <StatRow label="Total Links"    value={links.total ?? 0} />
          <StatRow label="Internal Links" value={links.internal ?? 0} />
          <StatRow label="External Links" value={links.external ?? 0} />
        </div>
      </div>

      <div className="section-group">
        <h3 className="section-group-title">Resources</h3>
        <div className="section-group-body">
          <StatRow label="Stylesheets"        value={assets.css_count ?? 0} />
          <StatRow label="Scripts"            value={assets.js_count ?? 0} />
          <BoolRow label="Favicon"            value={assets.favicon_detected} />
          <BoolRow label="Web Manifest (PWA)" value={assets.manifest_detected} />
          <BoolRow label="Sitemap Link"       value={assets.sitemap_link_detected} />
        </div>
      </div>
    </div>
  );
}

function StatRow({ label, value, bad }) {
  return (
    <div className="detail-row">
      <span className="detail-label">{label}</span>
      <span className="detail-value">
        {bad
          ? <span className="badge badge-warning">{value}</span>
          : <strong>{value}</strong>}
      </span>
    </div>
  );
}

function BoolRow({ label, value }) {
  return (
    <div className="detail-row">
      <span className="detail-label">{label}</span>
      <span className="detail-value">
        <span className={`badge ${value ? "badge-success" : "badge-neutral"}`}>
          {value ? "Detected" : "Not found"}
        </span>
      </span>
    </div>
  );
}
