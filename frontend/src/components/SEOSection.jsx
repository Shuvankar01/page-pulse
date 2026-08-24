/**
 * SEOSection — displays extended SEO metadata from the audit.
 */
export default function SEOSection({ seo, report }) {
  if (!seo) return <EmptySection message="SEO data unavailable." />;

  const headings = seo.headings || {};
  const og = seo.open_graph || {};
  const tc = seo.twitter_card || {};

  return (
    <div className="section-content">
      <SectionGroup title="Page Meta">
        <DetailRow label="Canonical URL"     value={seo.canonical_url} />
        <DetailRow label="Robots Meta"       value={seo.robots_meta} />
        <DetailRow label="Viewport"          value={seo.viewport} />
        <DetailRow label="Language"          value={seo.language} />
        <DetailRow label="Reading Time"      value={seo.reading_time_minutes ? `~${seo.reading_time_minutes} min` : null} />
        <DetailRow label="Schema.org"        value={seo.schema_org_detected ? "Detected" : "Not found"} boolean boolValue={seo.schema_org_detected} />
        <DetailRow label="JSON-LD"           value={seo.json_ld_detected ? "Detected" : "Not found"} boolean boolValue={seo.json_ld_detected} />
      </SectionGroup>

      <SectionGroup title="Open Graph">
        {Object.keys(og).length > 0
          ? Object.entries(og).map(([k, v]) => <DetailRow key={k} label={`og:${k}`} value={v} />)
          : <p className="section-empty-note">No Open Graph tags found.</p>
        }
      </SectionGroup>

      <SectionGroup title="Twitter Card">
        {Object.keys(tc).length > 0
          ? Object.entries(tc).map(([k, v]) => <DetailRow key={k} label={`twitter:${k}`} value={v} />)
          : <p className="section-empty-note">No Twitter Card tags found.</p>
        }
      </SectionGroup>

      <SectionGroup title="Heading Structure">
        {[1, 2, 3, 4, 5, 6].map((level) => {
          const data = headings[`h${level}`];
          if (!data) return null;
          return (
            <div key={level} className="heading-row">
              <span className="heading-tag">H{level}</span>
              <span className="heading-count badge-neutral">{data.count}</span>
              {data.texts?.slice(0, 2).map((t, i) => (
                <span key={i} className="heading-sample">{t}</span>
              ))}
            </div>
          );
        })}
      </SectionGroup>
    </div>
  );
}

function SectionGroup({ title, children }) {
  return (
    <div className="section-group">
      <h3 className="section-group-title">{title}</h3>
      <div className="section-group-body">{children}</div>
    </div>
  );
}

function DetailRow({ label, value, boolean: isBool, boolValue }) {
  const display = value ?? <span className="text-muted">—</span>;
  return (
    <div className="detail-row">
      <span className="detail-label">{label}</span>
      <span className="detail-value">
        {isBool ? (
          <span className={`badge ${boolValue ? "badge-success" : "badge-warning"}`}>
            {boolValue ? "Yes" : "No"}
          </span>
        ) : display}
      </span>
    </div>
  );
}

function EmptySection({ message }) {
  return <p className="section-empty-note">{message}</p>;
}
