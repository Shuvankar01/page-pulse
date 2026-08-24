/**
 * TabBar — horizontal tab navigation for the report sections.
 */
export default function TabBar({ tabs, activeTab, onChange }) {
  return (
    <div className="tab-bar" role="tablist" aria-label="Report sections">
      {tabs.map((tab) => (
        <button
          key={tab.id}
          role="tab"
          aria-selected={activeTab === tab.id}
          className={`tab-btn ${activeTab === tab.id ? "tab-btn--active" : ""}`}
          onClick={() => onChange(tab.id)}
        >
          <span className="tab-icon" aria-hidden="true">{tab.icon}</span>
          <span className="tab-label">{tab.label}</span>
        </button>
      ))}
    </div>
  );
}
