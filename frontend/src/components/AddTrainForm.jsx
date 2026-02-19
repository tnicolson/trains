import { useState, useEffect } from "react";
import { api } from "../api";

const EMPTY_FORM = {
  name: "",
  description: "",
  image_url: "",
  year_introduced: "",
  top_speed_kmh: "",
  number_built: "",
  train_type: "",
  manufacturer_id: "",
  operator_id: "",
};

export default function AddTrainForm({ train, onSaved, onCancel }) {
  const editing = Boolean(train);

  const [form, setForm] = useState(() => {
    if (!train) return EMPTY_FORM;
    return {
      name: train.name || "",
      description: train.description || "",
      image_url: train.image_url || "",
      year_introduced: train.year_introduced ?? "",
      top_speed_kmh: train.top_speed_kmh ?? "",
      number_built: train.number_built ?? "",
      train_type: train.train_type || "",
      manufacturer_id: train.manufacturer?.id ?? "",
      operator_id: train.operator?.id ?? "",
    };
  });
  const [manufacturers, setManufacturers] = useState([]);
  const [operators, setOperators] = useState([]);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    api.getManufacturers().then(setManufacturers);
    api.getOperators().then(setOperators);
  }, []);

  function handleChange(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setSaving(true);
    setError(null);

    const payload = {
      name: form.name,
      description: form.description,
      image_url: form.image_url,
      train_type: form.train_type,
      year_introduced: form.year_introduced
        ? parseInt(form.year_introduced)
        : null,
      top_speed_kmh: form.top_speed_kmh
        ? parseInt(form.top_speed_kmh)
        : null,
      number_built: form.number_built ? parseInt(form.number_built) : null,
      manufacturer_id: form.manufacturer_id
        ? parseInt(form.manufacturer_id)
        : null,
      operator_id: form.operator_id ? parseInt(form.operator_id) : null,
    };

    try {
      const result = editing
        ? await api.updateTrain(train.id, payload)
        : await api.createTrain(payload);
      onSaved(result);
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  return (
    <div className="add-train-form">
      <h2>{editing ? "Edit Train" : "Add a New Train"}</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-grid">
          <div className="form-group full-width">
            <label htmlFor="name">Train Name *</label>
            <input
              id="name"
              name="name"
              value={form.name}
              onChange={handleChange}
              required
              placeholder="e.g. Shinkansen N700S"
            />
          </div>

          <div className="form-group full-width">
            <label htmlFor="description">Description</label>
            <textarea
              id="description"
              name="description"
              value={form.description}
              onChange={handleChange}
              rows={3}
              placeholder="Tell us about this train..."
            />
          </div>

          <div className="form-group full-width">
            <label htmlFor="image_url">Image URL</label>
            <input
              id="image_url"
              name="image_url"
              value={form.image_url}
              onChange={handleChange}
              placeholder="https://example.com/train.jpg"
            />
          </div>

          <div className="form-group">
            <label htmlFor="year_introduced">Year Introduced</label>
            <input
              id="year_introduced"
              name="year_introduced"
              type="number"
              value={form.year_introduced}
              onChange={handleChange}
              placeholder="e.g. 2020"
            />
          </div>

          <div className="form-group">
            <label htmlFor="top_speed_kmh">Top Speed (km/h)</label>
            <input
              id="top_speed_kmh"
              name="top_speed_kmh"
              type="number"
              value={form.top_speed_kmh}
              onChange={handleChange}
              placeholder="e.g. 300"
            />
          </div>

          <div className="form-group">
            <label htmlFor="number_built">Number Built</label>
            <input
              id="number_built"
              name="number_built"
              type="number"
              value={form.number_built}
              onChange={handleChange}
              placeholder="e.g. 40"
            />
          </div>

          <div className="form-group">
            <label htmlFor="train_type">Type</label>
            <input
              id="train_type"
              name="train_type"
              value={form.train_type}
              onChange={handleChange}
              placeholder="e.g. High-speed EMU"
            />
          </div>

          <div className="form-group">
            <label htmlFor="manufacturer_id">Manufacturer</label>
            <select
              id="manufacturer_id"
              name="manufacturer_id"
              value={form.manufacturer_id}
              onChange={handleChange}
            >
              <option value="">— Select —</option>
              {manufacturers.map((m) => (
                <option key={m.id} value={m.id}>
                  {m.name}
                </option>
              ))}
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="operator_id">Operator</label>
            <select
              id="operator_id"
              name="operator_id"
              value={form.operator_id}
              onChange={handleChange}
            >
              <option value="">— Select —</option>
              {operators.map((o) => (
                <option key={o.id} value={o.id}>
                  {o.name}
                </option>
              ))}
            </select>
          </div>
        </div>

        {error && <p className="form-error">{error}</p>}

        <div className="form-actions">
          <button type="submit" className="btn-primary" disabled={saving}>
            {saving ? "Saving..." : editing ? "Save Changes" : "Add Train"}
          </button>
          <button type="button" className="btn-secondary" onClick={onCancel}>
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
