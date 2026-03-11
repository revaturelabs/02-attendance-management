import axios from 'axios';

const axiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
});

axiosInstance.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

axiosInstance.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    const apiError = error.response?.data;
    const structured = new Error(apiError?.message || error.message);
    (structured as any).errorCode = apiError?.error_code || 'UNKNOWN_ERROR';
    (structured as any).statusCode = error.response?.status || 500;
    return Promise.reject(structured);
  }
);

export default axiosInstance;
