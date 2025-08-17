export interface Backend {
  name: string;
  num_qubits: number;
  operational: boolean;
  pending_jobs: number;
  last_updated: string;
}

export interface Job {
  job_id: string;
  backend_name: string;
  status: string;
  creation_date: string;
  execution_type: string | null;
}