import axiosInstance from './axiosInstance';

export const authApi = {
  login: async (email: string, password: string) => {
    const response = await axiosInstance.post('/api/v1/auth/login', {
      email,
      password,
    });
    return response.data;
  },
  me: async () => {
    const response = await axiosInstance.get('/api/v1/auth/me');
    return response.data;
  },
};
