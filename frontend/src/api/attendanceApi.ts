import axiosInstance from './axiosInstance';
import {
  CheckInPayload,
  CheckOutPayload,
  AttendanceUpdatePayload,
  AttendanceListParams,
} from '../types/attendance.types';

export const attendanceApi = {
  checkIn: async (payload: CheckInPayload) => {
    const response = await axiosInstance.post('/api/v1/attendances/check-in', payload);
    return response.data;
  },

  checkOut: async (id: string, payload: CheckOutPayload) => {
    const response = await axiosInstance.post(`/api/v1/attendances/${id}/check-out`, payload);
    return response.data;
  },

  list: async (params: AttendanceListParams) => {
    const response = await axiosInstance.get('/api/v1/attendances', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/attendances/${id}`);
    return response.data;
  },

  update: async (id: string, payload: AttendanceUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/attendances/${id}`, payload);
    return response.data;
  },
};
