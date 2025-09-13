import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle token expiration
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API calls
export const authAPI = {
  login: async (username, password) => {
    const formData = new FormData();
    formData.append('username', username);
    formData.append('password', password);
    
    const response = await api.post('/api/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    });
    return response.data;
  },

  register: async (userData) => {
    const response = await api.post('/api/auth/register', userData);
    return response.data;
  },

  getProfile: async () => {
    const response = await api.get('/api/auth/profile');
    return response.data;
  },

  updateProfile: async (userData) => {
    const response = await api.put('/api/auth/profile', userData);
    return response.data;
  },
};

// Strategy API calls
export const strategyAPI = {
  getStrategies: async () => {
    const response = await api.get('/strategies/');
    return response.data;
  },

  getStrategy: async (id) => {
    const response = await api.get(`/strategies/${id}`);
    return response.data;
  },

  createStrategy: async (strategyData) => {
    const response = await api.post('/strategies/', strategyData);
    return response.data;
  },

  updateStrategy: async (id, strategyData) => {
    const response = await api.put(`/strategies/${id}`, strategyData);
    return response.data;
  },

  deleteStrategy: async (id) => {
    const response = await api.delete(`/strategies/${id}`);
    return response.data;
  },
};

// Backtest API calls
export const backtestAPI = {
  runBacktest: async (backtestData) => {
    const response = await api.post('/backtest/run', backtestData);
    return response.data;
  },

  getSymbols: async () => {
    const response = await api.get('/backtest/symbols');
    return response.data;
  },
};

export default api;

