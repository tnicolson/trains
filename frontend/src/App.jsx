import { useState, useEffect } from "react";
import { api } from "./api";
import TrainCard from "./components/TrainCard";
import TrainDetail from "./components/TrainDetail";
import AddTrainForm from "./components/AddTrainForm";
import "./App.css";

export default function App() {
  const [trains, setTrains] = useState([]);
  const [manufacturers, setManufacturers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedTrain, setSelectedTrain] = useState(null);
  const [showAddForm, setShowAddForm] = useState(false);
  const [editingTrain, setEditingTrain] = useState(null);
  const [filterMfr, setFilterMfr] = useState("");
  const [error, setError] = useState(null);

  async function loadTrains() {
    setLoading(true);
    setError(null);
    try {
      const [trainData, mfrData] = await Promise.all([
        api.getTrains(),
        api.getManufacturers(),
      ]);
      setTrains(trainData);
      setManufacturers(mfrData);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadTrains();
  }, []);

  const filteredTrains = filterMfr
    ? trains.filter((t) => t.manufacturer?.id === Number(filterMfr))
    : trains;

  function handleTrainSaved(updatedTrain) {
    setShowAddForm(false);
    setEditingTrain(null);
    if (updatedTrain) {
      setSelectedTrain(updatedTrain);
    }
    loadTrains();
  }

  if (editingTrain) {
    return (
      <div className="app">
        <header className="app-header">
          <h1>🚂 Train Spotter</h1>
        </header>
        <main className="app-main">
          <AddTrainForm
            train={editingTrain}
            onSaved={handleTrainSaved}
            onCancel={() => setEditingTrain(null)}
          />
        </main>
      </div>
    );
  }

  if (selectedTrain) {
    return (
      <div className="app">
        <TrainDetail
          train={selectedTrain}
          onBack={() => setSelectedTrain(null)}
          onEdit={setEditingTrain}
        />
      </div>
    );
  }

  if (showAddForm) {
    return (
      <div className="app">
        <header className="app-header">
          <h1>🚂 Train Spotter</h1>
        </header>
        <main className="app-main">
          <AddTrainForm
            onSaved={handleTrainSaved}
            onCancel={() => setShowAddForm(false)}
          />
        </main>
      </div>
    );
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>🚂 Train Spotter</h1>
        <p className="app-subtitle">Discover amazing trains from around the world</p>
        <button className="btn-primary" onClick={() => setShowAddForm(true)}>
          + Add a Train
        </button>
      </header>

      <main className="app-main">
        {loading && <p className="loading">Loading trains...</p>}
        {error && <p className="error-msg">Could not load trains: {error}</p>}

        {!loading && trains.length > 0 && (
          <div className="filter-bar">
            <label htmlFor="mfr-filter">Filter by manufacturer:</label>
            <select
              id="mfr-filter"
              value={filterMfr}
              onChange={(e) => setFilterMfr(e.target.value)}
            >
              <option value="">All manufacturers</option>
              {manufacturers.map((m) => (
                <option key={m.id} value={m.id}>
                  {m.name}
                </option>
              ))}
            </select>
            {filterMfr && (
              <button
                className="btn-clear-filter"
                onClick={() => setFilterMfr("")}
              >
                Clear filter
              </button>
            )}
          </div>
        )}

        {!loading && filteredTrains.length === 0 && !error && (
          <p className="empty">
            {filterMfr ? "No trains match that filter." : "No trains yet — add one!"}
          </p>
        )}

        <div className="train-grid">
          {filteredTrains.map((train) => (
            <TrainCard
              key={train.id}
              train={train}
              onSelect={setSelectedTrain}
            />
          ))}
        </div>
      </main>
    </div>
  );
}
