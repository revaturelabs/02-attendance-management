import { useState } from 'react';
import {
  Box,
  TextField,
  MenuItem,
  InputAdornment,
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';
import PageHeader from '../components/layout/PageHeader';
import AttendanceList from '../components/attendance/AttendanceList';
import { useAttendanceList } from '../hooks/useAttendance';
import { ATTENDANCE_STATUSES } from '../utils/constants';

export default function AttendancePage() {
  const [page, setPage] = useState(1);
  const [limit, setLimit] = useState(10);
  const [status, setStatus] = useState('');
  const [search, setSearch] = useState('');

  const { data, total, loading, error } = useAttendanceList({
    page,
    limit,
    status: status || undefined,
    search: search || undefined,
  });

  return (
    <>
      <PageHeader title="Attendance Records" actionLabel="Check In" actionPath="/check-in" />
      <Box sx={{ display: 'flex', gap: 2, mb: 2, flexWrap: 'wrap' }}>
        <TextField
          size="small"
          placeholder="Search records..."
          value={search}
          onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon />
              </InputAdornment>
            ),
          }}
          sx={{ minWidth: 250 }}
        />
        <TextField
          select
          size="small"
          label="Status"
          value={status}
          onChange={(e) => { setStatus(e.target.value); setPage(1); }}
          sx={{ minWidth: 150 }}
        >
          <MenuItem value="">All</MenuItem>
          {ATTENDANCE_STATUSES.map((s) => (
            <MenuItem key={s.value} value={s.value}>
              {s.label}
            </MenuItem>
          ))}
        </TextField>
      </Box>
      <AttendanceList
        data={data}
        total={total}
        page={page}
        limit={limit}
        loading={loading}
        error={error}
        onPageChange={setPage}
        onLimitChange={(l) => { setLimit(l); setPage(1); }}
      />
    </>
  );
}
