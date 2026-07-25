import React from "react";

function SkeletonLoader() {
  return (
    <div className="card glass-effect skeleton-card">
      <div className="skeleton-header">
        <div className="skeleton-title"></div>
        <div className="skeleton-link"></div>
      </div>
      <div className="grid-stats">
        {[...Array(6)].map((_, i) => (
          <div key={i} className="stat-item">
            <div className="skeleton-label"></div>
            <div className="skeleton-value"></div>
          </div>
        ))}
      </div>
      <div className="report-details">
        {[...Array(2)].map((_, i) => (
          <div key={i} className="detail-row">
            <div className="skeleton-label"></div>
            <div className="skeleton-text"></div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default SkeletonLoader;
