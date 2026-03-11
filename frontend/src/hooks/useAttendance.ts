import { useState, useEffect, useCallback } from 'react';
import { attendanceApi } from '../api/attendanceApi';
import {
  Attendance,
  AttendanceListParams,
  CheckInPayload,
  CheckOutPayload,
} from '../types/attendance.types';

export function useAttendanceList(params: AttendanceListParams) {
  const [data, setData] = useState<Attendance[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await attendanceApi.list(params);
      setData(res.data);
      setTotal(res.pagination.total);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch attendance records');
    } finally {
      setLoading(false);
    }
  }, [JSON.stringify(params)]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, total, loading, error, refetch: fetch };
}

export function useAttendanceDetail(id: string | undefined) {
  const [data, setData] = useState<Attendance | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await attendanceApi.getById(id);
      setData(res.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch attendance record');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, loading, error, refetch: fetch };
}

export function useCheckIn() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (payload: CheckInPayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await attendanceApi.checkIn(payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to check in');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}

export function useCheckOut() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (id: string, payload: CheckOutPayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await attendanceApi.checkOut(id, payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to check out');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}
