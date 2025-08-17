import os
import logging
import random
import time
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from datetime import datetime, timedelta

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Get IBM Quantum token from environment variables
IBM_QUANTUM_TOKEN = os.getenv("IBM_QUANTUM_TOKEN")
if not IBM_QUANTUM_TOKEN:
    logger.error("IBM_QUANTUM_TOKEN not found in environment variables")
    raise ValueError("IBM_QUANTUM_TOKEN not found in environment variables")

# Initialize FastAPI app
app = FastAPI(title="IBM Quantum Dashboard API", 
              description="API for fetching IBM Quantum backend status and jobs",
              version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import Qiskit modules here to avoid import errors if token is missing
from qiskit_ibm_runtime import QiskitRuntimeService

# Initialize Qiskit Runtime Service
service = None

# Try connecting to IBM Quantum service with the user's instance
try:
    # Connect using the specific CRN for the IBM Quantum service
    service = QiskitRuntimeService(channel="ibm_quantum_platform", token=IBM_QUANTUM_TOKEN, instance="crn:v1:bluemix:public:quantum-computing:us-east:a/5efe8766e3c842daa434f64d9789ae1a:4f2b20a1-29f9-4e1f-ab5c-220e7a63a38f::")
    
    logger.info("Successfully connected to IBM Quantum service using the provided CRN")
    
    # Get available backends for the user
    backends = service.backends()
    logger.info(f"Available backends: {[backend.name for backend in backends]}")
    
except Exception as e:
    logger.error(f"Failed to connect to IBM Quantum service: {str(e)}")
    service = None
    logger.info("Falling back to mock data for testing")

# Mock data for testing
class MockService:
    def backends(self):
        return [
            {"name": "ibmq_qasm_simulator", "configuration": {"n_qubits": 32}, "status": {"operational": True, "pending_jobs": 0}},
            {"name": "ibmq_armonk", "configuration": {"n_qubits": 1}, "status": {"operational": True, "pending_jobs": 3}},
            {"name": "ibmq_santiago", "configuration": {"n_qubits": 5}, "status": {"operational": False, "pending_jobs": 7}}
        ]
    
    def jobs(self, limit=10):
        # Generate dynamic mock data with current timestamp
        # Create a list to store our dynamic jobs
        dynamic_jobs = []
        
        # Generate random number of jobs between 3 and limit
        num_jobs = random.randint(3, min(10, limit))
        
        # Possible statuses and backends for variety
        statuses = ["COMPLETED", "RUNNING", "QUEUED", "ERROR", "CANCELLED"]
        backends = ["ibmq_qasm_simulator", "ibmq_armonk", "ibmq_santiago", "ibmq_lima", "ibmq_belem"]
        exec_types = ["simulation", "hardware"]
        
        # Generate jobs with unique timestamps and IDs
        for i in range(num_jobs):
            # Create slightly different timestamps for each job
            job_time = datetime.now() - timedelta(minutes=random.randint(0, 60))
            job_time_str = job_time.isoformat()
            
            # Random job details
            status = random.choice(statuses)
            backend = random.choice(backends)
            exec_type = "simulation" if backend == "ibmq_qasm_simulator" else random.choice(exec_types)
            
            # Create a unique job ID with timestamp and random component
            job_id = f"job-{int(time.time())}-{random.randint(1000, 9999)}-{i}"
            
            # Add job to our list
            dynamic_jobs.append({
                "job_id": job_id,
                "backend": backend,
                "status": status,
                "creation_date": job_time_str,
                "info": {"execution_type": exec_type}
            })
        
        return dynamic_jobs

# Use MockService as fallback if real service is not available
if service is None:
    service = MockService()

# Define response models
class BackendInfo(BaseModel):
    name: str
    num_qubits: int
    operational: bool
    pending_jobs: int
    last_updated: str

class JobInfo(BaseModel):
    job_id: str
    backend_name: str
    status: str
    creation_date: str
    execution_type: Optional[str] = None

@app.get("/")
async def root():
    return {"message": "IBM Quantum Dashboard API"}

@app.get("/backends", response_model=List[BackendInfo])
async def get_backends():
    if not service:
        raise HTTPException(status_code=503, detail="IBM Quantum service unavailable")
    
    try:
        backends = []
        for backend in service.backends():
            try:
                backends.append({
                    "name": backend.name,
                    "num_qubits": backend.configuration().n_qubits,
                    "operational": backend.status().operational,
                    "pending_jobs": backend.status().pending_jobs,
                    "last_updated": datetime.now().isoformat()
                })
            except Exception as e:
                logger.error(f"Error fetching backend {backend.name}: {str(e)}")
        
        return backends
    except Exception as e:
        logger.error(f"Error fetching backends: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error fetching backends: {str(e)}")

@app.get("/jobs", response_model=List[JobInfo])
async def get_jobs():
    if not service:
        raise HTTPException(status_code=503, detail="IBM Quantum service unavailable")
    
    try:
        # Get jobs from the service
        jobs_list = service.jobs(limit=20)  # Limit to 20 most recent jobs
        
        jobs = []
        for job in jobs_list:
            try:
                # Handle different data structures between real service and mock service
                if isinstance(service, MockService):
                    # Mock service format
                    job_info = {
                        "job_id": job["job_id"],
                        "backend_name": job["backend"],
                        "status": job["status"],
                        "creation_date": job["creation_date"],
                        "execution_type": job["info"]["execution_type"] if "info" in job and "execution_type" in job["info"] else None
                    }
                else:
                    # Real IBM Quantum service format
                    # Extract job details based on the actual IBM Quantum API response structure
                    job_info = {
                        "job_id": job.job_id,
                        "backend_name": job.backend().name,
                        "status": job.status().name,
                        "creation_date": job.creation_date().isoformat(),
                        "execution_type": "hardware" if not job.backend().configuration().simulator else "simulation"
                    }
                jobs.append(job_info)
            except Exception as e:
                job_id = job.get('job_id', job.job_id if hasattr(job, 'job_id') else 'unknown')
                logger.error(f"Error processing job {job_id}: {str(e)}")
        
        return jobs
    except Exception as e:
        logger.error(f"Error fetching jobs: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error fetching jobs: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)