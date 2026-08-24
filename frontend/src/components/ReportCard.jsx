import { useState } from "react";
import TabBar from "./TabBar";
import GradeGauge from "./GradeGauge";
import ScoreCard from "./ScoreCard";
import SEOSection from "./SEOSection";
import SecuritySection from "./SecuritySection";
import NetworkSection from "./NetworkSection";
import AssetsSection from "./AssetsSection";
import PerformanceSection from "./PerformanceSection";
import { getStatusVariant, getResponseTimeVariant } from "../constants/thresholds";

const TABS = [
  { id: "overview",     label: "Overview",     icon: "◎" },
  { id: "seo",          label: "SEO",           icon: "🔍" },
  { id: "security",     label: "Security",      icon: "🔒" },
  { id: "network",      label: "Network",       icon: "🌐" },
  { id: "assets",       label: "Assets",        icon: "📦" },
  { id: "performance",  label: "Performance",   icon: "⚡" },
];

export default function ReportCard({ report }) {
  const [activeTab, setActiveTab] = useState("overview");

  const scores = report.scores;
  const statusVariant = getStatusVariant(report.status);
  const timeVariant = getResponseTimeVariant(report.response_time_ms);

  return (
    <div className="report-card glass-effect fade-in">
      {/* ── Card header ────────────────────────────────────────────── */}
      <div className="report-header">
        <div className="report-header-left">
          {scores && (
            <GradeGauge
              grade={scores.overall_grade}
              score={scores.overall_score}
            />
          )}
          <div className="report-meta">
            <h2 className="report-title">Audit Results</h2>
            <a
              href={report.url}
              target="_blank"
              rel="noreferrer"
              className="link-external"
              aria-label={`Open ${report.url} in new tab`}
            >
              {report.url}
              <ExternalIcon />
            </a>
          </div>
        </div>

        <div className="report-header-badges">
          <span className={`badge badge-${statusVariant} badge-lg`}>
            HTTP {report.status}
          </span>
          <span className={`badge badge-${timeVariant} badge-lg`}>
            {report.response_time_ms} ms
          </span>
        </div>
      </div>

      {/* ── Score gauges ───────────────────────────────────────────── */}
      {scores && <ScoreCard scores={scores} />}

      {/* ── Tab navigation ─────────────────────────────────────────── */}
      <TabBar tabs={TABS} activeTab={activeTab} onChange={setActiveTab} />

      {/* ── Tab panels ─────────────────────────────────────────────── */}
      <div className="tab-panel" role="tabpanel">
        {activeTab === "overview" && <OverviewTab report={report} />}
        {activeTab === "seo"         && <SEOSection seo={report.seo} report={report} />}
        {activeTab === "security"    && <SecuritySection security={report.security} />}
        {activeTab === "network"     && <NetworkSection network={report.network} report={report} />}
        {activeTab === "assets"      && <AssetsSection assets={report.assets} />}
        {activeTab === "performance" && (
          <PerformanceSection
            performance={report.performance}
            responseTimeMs={report.response_time_ms}
          />
        )}
      </div>
    </div>
  );
}

/* ── Overview tab — core metrics grid + detail rows ─────────────────────── */
function OverviewTab({ report }) {
  const wordCount = (report.word_count || 0).toLocaleString();

  return (
    <div className="section-content">
      {/* Key stats grid */}
      <div className="grid-stats">
        <StatItem label="H1 Count"      value={report.h1_count}
          badge={report.h1_count === 1 ? "success" : report.h1_count === 0 ? "error" : "warning"} />
        <StatItem label="Word Count"    value={wordCount} />
        <StatItem label="Images Missing ALT" value={report.images_missing_alt}
          badge={report.images_missing_alt === 0 ? "success" : "warning"} />
        <StatItem label="Redirects"     value={report.redirect_count ?? 0}
          badge={report.redirect_count > 0 ? "warning" : "success"} />
        <StatItem label="Content Type"  value={report.content_type || "—"} small />
        <StatItem label="Final URL"
          value={report.final_url && report.final_url !== report.url ? "Redirected" : "Direct"}
          badge={report.redirected ? "warning" : "success"} />
      </div>

      {/* Detail rows */}
      <div className="report-details">
        <DetailRow label="Page Title"
          value={report.title || <span className="text-muted">No title found</span>} />
        <DetailRow label="Meta Description"
          value={report.meta_description || <span className="text-muted">No meta description found</span>} />
        {report.final_url && report.final_url !== report.url && (
          <DetailRow label="Final URL" value={report.final_url} mono />
        )}
      </div>
    </div>
  );
}

function StatItem({ label, value, badge, small }) {
  return (
    <div className="stat-item">
      <span className="stat-label">{label}</span>
      <div className={`stat-value ${small ? "stat-value--small" : ""}`}>
        {badge
          ? <span className={`badge badge-${badge}`}>{value}</span>
          : value}
      </div>
    </div>
  );
}

function DetailRow({ label, value, mono }) {
  return (
    <div className="detail-row">
      <span className="detail-label">{label}</span>
      <span className={`detail-value ${mono ? "mono" : ""}`}>{value}</span>
    </div>
  );
}

function ExternalIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
      strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"
      className="icon-small" aria-hidden="true">
      <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6" />
      <polyline points="15 3 21 3 21 9" />
      <line x1="10" y1="14" x2="21" y2="3" />
    </svg>
  );
}
