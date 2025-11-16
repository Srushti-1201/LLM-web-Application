# LLM Web Application

This is a web application for building and submitting pipelines using a node-based interface. It consists of a React frontend and a FastAPI backend.

## Project Structure

- `backend/`: FastAPI backend server
  - `main.py`: Main FastAPI application with pipeline parsing endpoint
- `frontend/`: React frontend application
  - `src/`: Source code
    - `nodes/`: Node components for the pipeline builder
    - `App.js`: Main application component
    - `ui.js`: UI management and event handlers
    - `submit.js`: Pipeline submission logic
    - `toolbar.js`: Toolbar component
    - `draggableNode.js`: Draggable node component
    - `store.js`: State management
  - `public/`: Static assets
  - `package.json`: Frontend dependencies and scripts

## Features

- Node-based pipeline builder using React Flow
- Various node types: Text, LLM, Input, Output, Timer, Transform, Filter, Aggregator, Logger
- Pipeline validation (DAG detection)
- Submit pipelines to backend for processing

## Setup and Installation

### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install fastapi uvicorn pydantic
   ```

3. Run the backend server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

### Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000` and will proxy API requests to the backend at `http://localhost:8000`.

## Usage

1. Open the application in your browser
2. Drag and drop nodes from the toolbar onto the canvas
3. Connect nodes by dragging from output handles to input handles
4. Configure node properties as needed
5. Click the "Submit Pipeline" button to validate and submit the pipeline

## API Endpoints

- `GET /`: Health check endpoint
- `POST /pipelines/parse`: Parse and validate pipeline structure

## Technologies Used

- Frontend: React, React Flow, UUID
- Backend: FastAPI, Pydantic
- Styling: CSS

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.
