# Train Spotter

A web app for exploring and cataloguing trains from around the world.

## Tech Stack

- **Backend**: Python, FastAPI, TortoiseORM, SQLite
- **Frontend**: React (Vite)

## Getting Started

### 1. Start the backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Seed the database with some famous trains
python seed.py

# Run the API server
uvicorn app.main:app --reload
```

The API will be at http://localhost:8000 and docs at http://localhost:8000/docs.

### 2. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

The app will be at http://localhost:5173.

## Project Structure

```
trains/
├── backend/
│   ├── app/
│   │   ├── models.py          # Train, Manufacturer, Operator models
│   │   ├── schemas.py         # Pydantic request/response schemas
│   │   ├── main.py            # FastAPI app setup
│   │   └── routers/           # API route handlers
│   │       ├── trains.py
│   │       ├── manufacturers.py
│   │       └── operators.py
│   ├── seed.py                # Populate DB with sample trains
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── App.jsx            # Main app with routing
│       ├── api.js             # API client
│       └── components/
│           ├── TrainCard.jsx   # Card view for train grid
│           ├── TrainDetail.jsx # Full detail view for a train
│           └── AddTrainForm.jsx# Form to add new trains
└── README.md
```

## API Endpoints

| Method | Path                         | Description          |
|--------|------------------------------|----------------------|
| GET    | `/api/trains/`               | List all trains      |
| POST   | `/api/trains/`               | Create a train       |
| GET    | `/api/trains/{id}`           | Get a single train   |
| PUT    | `/api/trains/{id}`           | Update a train       |
| DELETE | `/api/trains/{id}`           | Delete a train       |
| GET    | `/api/manufacturers/`        | List manufacturers   |
| POST   | `/api/manufacturers/`        | Create a manufacturer|
| GET    | `/api/operators/`            | List operators       |
| POST   | `/api/operators/`            | Create an operator   |
