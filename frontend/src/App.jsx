import { useState, useEffect, useCallback } from "react";
import api from "./services/api";
import AuditForm from "./components/AuditForm";
import ReportCard from "./components/ReportCard";
import SkeletonLoader from "./components/SkeletonLoader";
import HistoryList from "./components/HistoryList";
import ThemeToggle from "./components/ThemeToggle";
import "./App.css";

const HISTORY_KEY = "pagepulse_history";
const THEME_KEY = "pagepulse_theme";
const MAX_HISTORY = 10;

function App() {
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [report, setReport] = useState(null);
  const [error, setError] = useState("");
  const [history, setHistory] = useState([]);
  const [copied, setCopied] = useState(false);

  // Theme: check localStorage, then system preference
  const getInitialTheme = () => {
    const saved = localStorage.getItem(THEME_KEY);
    if (saved) return saved;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  };
  const [theme, setTheme] = useState(getInitialTheme);

  // Apply theme to document
  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem(THEME_KEY, theme);
  }, [theme]);

  // Load history from localStorage on mount
  useEffect(() => {
    try {
      const saved = JSON.parse(localStorage.getItem(HISTORY_KEY) || "[]");
      setHistory(saved);
    } catch {
      setHistory([]);
    }
  }, []);

  const toggleTheme = () => {
    setTheme((prev) => (prev === "dark" ? "light" : "dark"));
  };

  const saveToHistory = (reportData) => {
    const entry = {
      url: reportData.url,
      status: reportData.status,
      response_time_ms: reportData.response_time_ms,
      timestamp: new Date().toISOString(),
    };
    const updated = [entry, ...history.filter((h) => h.url !== entry.url)].slice(0, MAX_HISTORY);
    setHistory(updated);
    localStorage.setItem(HISTORY_KEY, JSON.stringify(updated));
  };

  const clearHistory = () => {
    setHistory([]);
    localStorage.removeItem(HISTORY_KEY);
  };

  const analyseWebsite = useCallback(async () => {
    if (!url.trim()) {
      setError("Please enter a website URL.");
      return;
    }

    setLoading(true);
    setError("");
    setReport(null);

    try {
      const response = await api.post("/audit", { url });
      setReport(response.data);
      saveToHistory(response.data);
    } catch (err) {
      if (err.response) {
        setError(err.response.data.detail || "An error occurred.");
      } else {
        setError("Backend server is not running.");
      }
    } finally {
      setLoading(false);
    }
  }, [url, history]);

  const handleHistorySelect = (selectedUrl) => {
    setUrl(selectedUrl);
  };

  const handleReset = () => {
    setUrl("");
    setReport(null);
    setError("");
  };

  const handleCopyJson = async () => {
    if (!report) return;
    try {
      await navigator.clipboard.writeText(JSON.stringify(report, null, 2));
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Clipboard API might not be available
    }
  };

  return (
    <div className="app">
      {/* Navigation */}
      <nav className="navbar">
        <div className="nav-brand">
          <span className="brand-icon">⚡</span>
          <span className="brand-text">Page Pulse</span>
        </div>
        <ThemeToggle theme={theme} toggleTheme={toggleTheme} />
      </nav>

      {/* Hero */}
      <header className="hero">
        <div className="hero-glow"></div>
        <h1 className="hero-title">
          Audit any website<br />
          <span className="gradient-text">in seconds.</span>
        </h1>
        <p className="hero-subtitle">
          Instant SEO and accessibility insights. Check HTTP status, response time,
          missing alt tags, meta descriptions, and more.
        </p>
      </header>

      {/* Main Content */}
      <main className="main-content">
        <AuditForm
          url={url}
          setUrl={setUrl}
          onSubmit={analyseWebsite}
          loading={loading}
          error={error}
        />

        {/* Action buttons row */}
        {(report || error) && (
          <div className="action-row">
            {report && (
              <button onClick={handleCopyJson} className="btn-secondary" aria-label="Copy JSON">
                {copied ? "✓ Copied!" : "Copy JSON"}
              </button>
            )}
            <button onClick={handleReset} className="btn-secondary" aria-label="Reset">
              Reset
            </button>
          </div>
        )}

        {loading && <SkeletonLoader />}

        {report && !loading && <ReportCard report={report} />}

        <HistoryList
          history={history}
          onSelect={handleHistorySelect}
          onClear={clearHistory}
        />
      </main>

      {/* Footer */}
      <footer className="footer">
        <p>
          Built for{" "}
          <a
            href="https://digitalheroesco.com"
            target="_blank"
            rel="noreferrer"
          >
            Digital Heroes Training Task
          </a>
        </p>
      </footer>
    </div>
  );
}

export default App;