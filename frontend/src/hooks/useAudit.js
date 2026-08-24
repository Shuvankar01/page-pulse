import { useState, useCallback } from "react";
import api from "../services/api";
import { useLocalStorage } from "./useLocalStorage";

const MAX_HISTORY = 10;

/**
 * Custom hook encapsulating all audit state and logic.
 * Extracted from App.jsx to keep it lean.
 */
export function useAudit() {
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [report, setReport] = useState(null);
  const [error, setError] = useState("");
  const [history, setHistory, clearStoredHistory] = useLocalStorage("pagepulse_history", []);

  const saveToHistory = useCallback(
    (reportData) => {
      const entry = {
        url: reportData.url,
        status: reportData.status,
        response_time_ms: reportData.response_time_ms,
        overall_grade: reportData.scores?.overall_grade ?? null,
        timestamp: new Date().toISOString(),
      };
      // Deduplicate by URL; most recent wins
      setHistory((prev) =>
        [entry, ...prev.filter((h) => h.url !== entry.url)].slice(0, MAX_HISTORY)
      );
    },
    [setHistory]
  );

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
        setError(err.response.data.detail || "An unexpected error occurred.");
      } else {
        setError("Cannot connect to the backend server.");
      }
    } finally {
      setLoading(false);
    }
  }, [url, saveToHistory]);

  const reset = useCallback(() => {
    setUrl("");
    setReport(null);
    setError("");
  }, []);

  const clearHistory = useCallback(() => {
    clearStoredHistory();
  }, [clearStoredHistory]);

  return {
    url, setUrl,
    loading,
    report,
    error,
    history,
    analyseWebsite,
    reset,
    clearHistory,
  };
}
