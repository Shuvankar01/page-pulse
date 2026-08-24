import { useState } from "react";

/**
 * JsonViewer — modal that shows the full audit JSON and allows downloading it.
 */
export default function JsonViewer({ report, onClose }) {
  const [copied, setCopied] = useState(false);
  const json = JSON.stringify(report, null, 2);

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(json);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Clipboard API not available
    }
  };

  const handleDownload = () => {
    const blob = new Blob([json], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    const hostname = new URL(report.url).hostname.replace(/\./g, "-");
    a.href = url;
    a.download = `pagepulse-${hostname}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div
      className="modal-overlay"
      role="dialog"
      aria-modal="true"
      aria-label="JSON Export"
      onClick={(e) => { if (e.target === e.currentTarget) onClose(); }}
    >
      <div className="modal-box">
        <div className="modal-header">
          <h2 className="modal-title">Audit JSON</h2>
          <div className="modal-actions">
            <button className="btn-secondary" onClick={handleCopy}>
              {copied ? "✓ Copied" : "Copy"}
            </button>
            <button className="btn-secondary" onClick={handleDownload}>
              Download
            </button>
            <button className="btn-ghost" onClick={onClose} aria-label="Close">✕</button>
          </div>
        </div>
        <pre className="json-pre"><code>{json}</code></pre>
      </div>
    </div>
  );
}
