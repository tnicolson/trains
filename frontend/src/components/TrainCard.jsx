export default function TrainCard({ train, onSelect }) {
  const placeholderImg =
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='250' fill='%23e2e8f0'%3E%3Crect width='400' height='250'/%3E%3Ctext x='50%25' y='50%25' dominant-baseline='middle' text-anchor='middle' font-family='sans-serif' font-size='40' fill='%2394a3b8'%3E🚂%3C/text%3E%3C/svg%3E";

  return (
    <div className="train-card" onClick={() => onSelect(train)}>
      <div className="train-card-image">
        <img
          src={train.image_url || placeholderImg}
          alt={train.name}
          onError={(e) => {
            e.target.src = placeholderImg;
          }}
        />
      </div>
      <div className="train-card-body">
        <h3 className="train-card-title">{train.name}</h3>
        <div className="train-card-facts">
          {train.year_introduced && (
            <span className="fact">
              <span className="fact-label">Year</span>
              <span className="fact-value">{train.year_introduced}</span>
            </span>
          )}
          {train.top_speed_kmh && (
            <span className="fact">
              <span className="fact-label">Top Speed</span>
              <span className="fact-value">{train.top_speed_kmh} km/h</span>
            </span>
          )}
          {train.train_type && (
            <span className="fact">
              <span className="fact-label">Type</span>
              <span className="fact-value">{train.train_type}</span>
            </span>
          )}
        </div>
        {train.manufacturer && (
          <p className="train-card-meta">
            Made by <strong>{train.manufacturer.name}</strong>
            {train.manufacturer.country && ` (${train.manufacturer.country})`}
          </p>
        )}
        {train.operator && (
          <p className="train-card-meta">
            Operated by <strong>{train.operator.name}</strong>
          </p>
        )}
      </div>
    </div>
  );
}
