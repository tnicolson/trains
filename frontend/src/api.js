const BASE = "http://localhost:8000/api";

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const detail = await res.text();
    throw new Error(`API error ${res.status}: ${detail}`);
  }
  if (res.status === 204) return null;
  return res.json();
}

export const api = {
  getTrains: () => request("/trains/"),
  getTrain: (id) => request(`/trains/${id}`),
  createTrain: (data) =>
    request("/trains/", { method: "POST", body: JSON.stringify(data) }),
  updateTrain: (id, data) =>
    request(`/trains/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  deleteTrain: (id) => request(`/trains/${id}`, { method: "DELETE" }),

  getManufacturers: () => request("/manufacturers/"),
  createManufacturer: (data) =>
    request("/manufacturers/", { method: "POST", body: JSON.stringify(data) }),

  getOperators: () => request("/operators/"),
  createOperator: (data) =>
    request("/operators/", { method: "POST", body: JSON.stringify(data) }),
};
