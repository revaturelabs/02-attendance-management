export interface Attendance {
  _id: string;
  attendance_number: string;
  employee_id: string;
  status: string;
  check_in_time: string;
  check_out_time: string | null;
  duration_minutes: number | null;
  notes: string | null;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface CheckInPayload {
  employee_id: string;
  notes?: string;
}

export interface CheckOutPayload {
  version: number;
}

export interface AttendanceUpdatePayload {
  status?: string;
  notes?: string;
  version: number;
}

export interface AttendanceListParams {
  page?: number;
  limit?: number;
  status?: string;
  employee_id?: string;
  date_from?: string;
  date_to?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
