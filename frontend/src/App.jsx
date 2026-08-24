import { useState, useEffect } from "react";

import { useAudit } from "./hooks/useAudit";
import { useLocalStorage } from "./hooks/useLocalStorage";

import AuditForm from "./components/AuditForm";
import ReportCard from "./components/ReportCard";
import SkeletonLoader from "./components/SkeletonLoader";
import HistoryList from "./components/HistoryList";
import ThemeToggle from "./components/ThemeToggle";
import JsonViewer from "./components/JsonViewer";

import "./App.css";

export default function App() {
  // ── Theme ────────────────────────────────────────────────────────────────
  const getInitialTheme = () => {
    const saved = localStorage.getItem("pagepulse_theme");
    if (saved) return saved;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  };
  const [theme, setTheme] = useState(getInitialTheme);

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("pagepulse_theme", theme);
  }, [theme]);

  const toggleTheme = () => setTheme((t) => (t === "dark" ? "light" : "dark"));

  // ── Audit logic (via custom hook) ────────────────────────────────────────
  const { url, setUrl, loading, report, error, history, analyseWebsite, reset, clearHistory } =
    useAudit();

  // ── JSON export modal ────────────────────────────────────────────────────
  const [showJson, setShowJson] = useState(false);

  // Close JSON modal when a new audit starts
  useEffect(() => {
    if (loading) setShowJson(false);
  }, [loading]);

  return (
    <div className="app">
      {/* ── Navbar ───────────────────────────────────────────────────── */}
      <nav className="navbar">
        <div className="nav-brand">
          <span className="brand-icon" aria-hidden="true">⚡</span>
          <span className="brand-text">Page Pulse</span>
          <span className="brand-tag">Intelligence Platform</span>
        </div>
        <ThemeToggle theme={theme} toggleTheme={toggleTheme} />
      </nav>

      {/* ── Hero ─────────────────────────────────────────────────────── */}
      <header className="hero">
        <div className="hero-glow" aria-hidden="true" />
        <h1 className="hero-title">
          Website Intelligence,{" "}
          <span className="gradient-text">in seconds.</span>
        </h1>
        <p className="hero-subtitle">
          Deep SEO, security, performance, and network analysis — instantly.
          Paste any URL and get a full intelligence report.
        </p>
      </header>

      {/* ── Main ─────────────────────────────────────────────────────── */}
      <main className="main-content">
        {/* Input form */}
        <AuditForm
          url={url}
          setUrl={setUrl}
          onSubmit={analyseWebsite}
          loading={loading}
          error={error}
        />

        {/* Action row (shows when there's a result) */}
        {(report || error) && !loading && (
          <div className="action-row">
            {report && (
              <button
                className="btn-secondary"
                onClick={() => setShowJson(true)}
                aria-label="Export JSON"
              >
                Export JSON
              </button>
            )}
            <button className="btn-secondary" onClick={reset} aria-label="New audit">
              New Audit
            </button>
          </div>
        )}

        {/* Loading skeleton */}
        {loading && <SkeletonLoader />}

        {/* Report */}
        {report && !loading && <ReportCard report={report} />}

        {/* History */}
        <HistoryList
          history={history}
          onSelect={setUrl}
          onClear={clearHistory}
        />
      </main>

      {/* ── Footer ───────────────────────────────────────────────────── */}
      <footer className="footer">
        <p>
          <strong>Page Pulse</strong> — Website Intelligence Platform &nbsp;·&nbsp;
          Open source &nbsp;·&nbsp;
          <a href="/docs" target="_blank" rel="noreferrer">API Docs</a>
        </p>
      </footer>

      {/* ── JSON modal ───────────────────────────────────────────────── */}
      {showJson && report && (
        <JsonViewer report={report} onClose={() => setShowJson(false)} />
      )}
    </div>
  );
}