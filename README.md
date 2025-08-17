# IBM Quantum Dashboard

A full-stack application for monitoring IBM Quantum backends and jobs. This project consists of a FastAPI backend and a React frontend with TypeScript and Tailwind CSS.

## Project Structure

```
├── backend/           # FastAPI backend
│   ├── main.py        # Main application file
│   ├── requirements.txt # Python dependencies
│   └── .env           # Environment variables (create this file)
└── frontend/          # React frontend
    ├── src/           # Source code
    │   ├── components/ # React components
    │   ├── services/  # API services
    │   └── types/     # TypeScript type definitions
    └── public/        # Static assets
```

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn
- IBM Quantum account (for API token)

## Backend Setup

1. **Set up a virtual environment**:

   ```bash
   # Navigate to the project root
   cd path/to/project
   
   # Create a virtual environment
   python -m venv backend/venv
   
   # Activate the virtual environment
   # On Windows:
   backend\venv\Scripts\activate
   # On macOS/Linux:
   # source backend/venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   # With the virtual environment activated
   pip install -r backend/requirements.txt
   ```

3. **Configure environment variables**:

   Create a `.env` file in the `backend` directory with the following content:

   ```
   # IBM Quantum API Token
   IBM_QUANTUM_TOKEN=your_ibm_quantum_token_here
   ```

   Replace `your_ibm_quantum_token_here` with your actual IBM Quantum API token. You can obtain this token from the [IBM Quantum](https://quantum-computing.ibm.com/) platform.

4. **Run the backend server**:

   ```bash
   # With the virtual environment activated
   cd backend
   uvicorn main:app --reload
   ```

   The API will be available at http://localhost:8000

## Frontend Setup

1. **Install dependencies**:

   ```bash
   # Navigate to the frontend directory
   cd frontend
   
   # Install dependencies
   npm install
   # or if you use yarn
   # yarn install
   ```

2. **Start the development server**:

   ```bash
   # In the frontend directory
   npm run dev
   # or with yarn
   # yarn dev
   ```

   The frontend will be available at http://localhost:5173

## Usage

Once both the backend and frontend are running:

1. Open your browser and navigate to http://localhost:5173
2. The dashboard will display information about available quantum backends and jobs
3. You can switch between the Backends and Jobs tabs to view different information

## Notes

- The backend is currently configured to use mock data for testing purposes. To use real IBM Quantum data, modify the `main.py` file to use the actual QiskitRuntimeService instead of the mock service.
- Make sure to keep your IBM Quantum token secure and never commit it to version control.

## Troubleshooting

- If you encounter CORS issues, ensure the backend CORS middleware is properly configured in `main.py`.
- If the frontend cannot connect to the backend, check that the API URL in `frontend/src/services/api.ts` matches your backend URL.
- For any IBM Quantum API issues, verify your token is valid and has the necessary permissions.