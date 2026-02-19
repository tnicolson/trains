export default function TrainDetail({ train, onBack, onEdit }) {
  if (!train) return null;

  const placeholderImg =
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='800' height='400' fill='%23e2e8f0'%3E%3Crect width='800' height='400'/%3E%3Ctext x='50%25' y='50%25' dominant-baseline='middle' text-anchor='middle' font-family='sans-serif' font-size='60' fill='%2394a3b8'%3E🚂%3C/text%3E%3C/svg%3E";

  return (
    <div className="train-detail">
      <div className="detail-nav">
        <button className="back-btn" onClick={onBack}>
          ← Back to all trains
        </button>
        <button className="btn-edit" onClick={() => onEdit(train)}>
          Edit Train
        </button>
      </div>

      <div className="detail-hero">
        <img
          src={train.image_url || placeholderImg}
          alt={train.name}
          onError={(e) => {
            e.target.src = placeholderImg;
          }}
        />
      </div>

      <h2 className="detail-title">{train.name}</h2>

      {train.description && (
        <p className="detail-description">{train.description}</p>
      )}

      <div className="detail-facts">
        {train.year_introduced && (
          <div className="detail-fact">
            <div className="detail-fact-value">{train.year_introduced}</div>
            <div className="detail-fact-label">Year Introduced</div>
          </div>
        )}
        {train.top_speed_kmh && (
          <div className="detail-fact">
            <div className="detail-fact-value">{train.top_speed_kmh} km/h</div>
            <div className="detail-fact-label">Top Speed</div>
          </div>
        )}
        {train.number_built && (
          <div className="detail-fact">
            <div className="detail-fact-value">{train.number_built}</div>
            <div className="detail-fact-label">Number Built</div>
          </div>
        )}
        {train.train_type && (
          <div className="detail-fact">
            <div className="detail-fact-value">{train.train_type}</div>
            <div className="detail-fact-label">Type</div>
          </div>
        )}
      </div>

      <div className="detail-relations">
        {train.manufacturer && (
          <div className="detail-relation">
            <h4>Manufacturer</h4>
            <p>
              {train.manufacturer.name}
              {train.manufacturer.country &&
                ` — ${train.manufacturer.country}`}
              {train.manufacturer.founded_year &&
                ` (founded ${train.manufacturer.founded_year})`}
            </p>
          </div>
        )}
        {train.operator && (
          <div className="detail-relation">
            <h4>Operator</h4>
            <p>
              {train.operator.name}
              {train.operator.country && ` — ${train.operator.country}`}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
