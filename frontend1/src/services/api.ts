import axios from 'axios';
import { Backend, Job } from '../types';

const API_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const fetchBackends = async (): Promise<Backend[]> => {
  try {
    const response = await api.get<Backend[]>('/backends');
    return response.data;
  } catch (error) {
    console.error('Error fetching backends:', error);
    return [];
  }
};

export const fetchJobs = async (): Promise<Job[]> => {
  try {
    const response = await api.get<Job[]>('/jobs');
    return response.data;
  } catch (error) {
    console.error('Error fetching jobs:', error);
    return [];
  }
};

export default api;