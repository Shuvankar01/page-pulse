import React from "react";

function AuditForm({ url, setUrl, onSubmit, loading, error }) {
  return (
    <div className="audit-form-container">
      <form
        className="search-box"
        onSubmit={(e) => {
          e.preventDefault();
          onSubmit();
        }}
      >
        <div className="input-group">
          <input
            type="url"
            placeholder="https://example.com"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            disabled={loading}
            required
            aria-label="Website URL"
          />
          <button type="submit" disabled={loading || !url.trim()} className="btn-primary">
            {loading ? (
              <span className="loader"></span>
            ) : (
              "Analyse"
            )}
          </button>
        </div>
      </form>
      {error && (
        <div className="error-alert" role="alert">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="12" y1="8" x2="12" y2="12"></line>
            <line x1="12" y1="16" x2="12.01" y2="16"></line>
          </svg>
          <span>{error}</span>
        </div>
      )}
    </div>
  );
}

export default AuditForm;
